#!/usr/bin/env python3
"""Check that replayed host events are actually wired to the relevant hook."""
import json
import pathlib
import re
import os
import shutil
import subprocess
import tempfile
import time
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOSTS = {
    'claude-code': ('hooks/hooks.json', 'PreToolUse', 'Write', 'PostToolUse'),
    'codex': ('hooks/hooks-codex.json', 'PreToolUse', 'apply_patch', 'PostToolUse'),
    'codebuddy': ('hooks/hooks-codebuddy.json', 'PreToolUse', 'Write', 'PostToolUse'),
    'dsh': ('hooks/hooks-dsh.json', 'PreToolUse', 'write', 'PostToolUse'),
    'trae': ('hooks/hooks-trae.json', 'PreToolUse', 'Write', 'PostToolUse'),
    'gemini': ('hooks/hooks-gemini.json', 'BeforeTool', 'write_file', 'AfterTool'),
    'copilot': ('.copilot-plugin/com.github.copilot/hooks/hooks.json', 'PreToolUse', 'Write', 'PostToolUse'),
}


def commands(doc, event, tool=None, field='bash'):
    result = []
    for group in doc['hooks'].get(event, []):
        matcher = group.get('matcher')
        if tool is not None and matcher and not re.fullmatch(matcher, tool):
            continue
        for hook in group.get('hooks', [group]):
            result.append(hook.get('command', hook.get(field, '')))
    return result


class HostConfigurationTests(unittest.TestCase):
    def test_copilot_marketplace_installs_a_separate_package(self):
        self.assertFalse((ROOT / 'plugin.json').exists(), 'Codex must not select Agent Plugins format')
        market = json.loads((ROOT / '.github/plugin/marketplace.json').read_text(encoding='utf-8'))
        self.assertEqual(market['name'], 'taskflow')
        self.assertEqual(market['plugins'][0]['name'], 'taskflow')
        self.assertEqual((ROOT / market['plugins'][0]['source']).resolve(), ROOT / '.copilot-plugin')
        with tempfile.TemporaryDirectory(prefix='.copilot-package-', dir=ROOT) as temp:
            bundle = pathlib.Path(temp) / 'taskflow'
            bash = shutil.which('bash')
            self.assertIsNotNone(bash, 'Bash is required for Copilot packaging')
            subprocess.run([bash, 'tools/build-copilot', bundle.as_posix()], cwd=ROOT, check=True)
            self.assertTrue((bundle / 'plugin.json').is_file())
            self.assertTrue((bundle / 'skills/taskflow/SKILL.md').is_file())
            doc = json.loads((bundle / 'com.github.copilot/hooks/hooks.json').read_text(encoding='utf-8'))
            for hooks in doc['hooks'].values():
                for hook in hooks:
                    for field in ('bash', 'powershell'):
                        script = re.search(r'\$\{PLUGIN_ROOT\}/([^"]+)', hook[field])
                        self.assertIsNotNone(script)
                        self.assertTrue((bundle / script.group(1)).is_file(), hook[field])

    def test_copilot_standard_manifest_and_skill(self):
        manifest = json.loads((ROOT / '.copilot-plugin/plugin.json').read_text(encoding='utf-8'))
        package = json.loads((ROOT / 'package.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['$schema'], 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json')
        self.assertEqual(manifest['version'], package['version'])
        self.assertFalse({'skills', 'hooks'} & manifest.keys())
        self.assertTrue((ROOT / '.copilot-plugin/com.github.copilot/hooks/hooks.json').is_file())
        skill = (ROOT / 'skills/taskflow/SKILL.md').read_text(encoding='utf-8')
        self.assertLess(len(skill.splitlines()), 500)
        self.assertIn('references/task-selection-and-governance.md', skill)
        self.assertTrue((ROOT / 'skills/taskflow/references/task-selection-and-governance.md').is_file())

    def test_gate_and_diagnostics_are_wired(self):
        for host, (path, event, tool, post) in HOSTS.items():
            with self.subTest(host=host):
                doc = json.loads((ROOT / path).read_text(encoding='utf-8'))
                self.assertTrue(any('capability-gate' in c for c in commands(doc, event, tool)))
                self.assertFalse(any('capability-gate' in c for c in commands(doc, event, 'read_file')))
                self.assertTrue(any('diagnostic-event' in c for c in commands(doc, 'SessionStart')))
                self.assertTrue(any('diagnostic-event' in c for c in commands(doc, post)))
                if host != 'copilot':
                    prompt_event = 'BeforeAgent' if host == 'gemini' else 'UserPromptSubmit'
                    self.assertTrue(any('diagnostic-event' in c for c in commands(doc, prompt_event)))

    def test_gemini_windows_has_matching_diagnostics(self):
        doc = json.loads((ROOT / 'hooks/hooks-gemini-windows.json').read_text(encoding='utf-8'))
        for event in ('SessionStart', 'BeforeAgent', 'AfterTool'):
            with self.subTest(event=event):
                self.assertTrue(any('diagnostic-event' in c for c in commands(doc, event)))

    def test_configured_gates_deny_and_allow(self):
        env = os.environ.copy()
        for key in ('TASKFLOW_TASK_ID', 'TASKFLOW_PHASE', 'TASKFLOW_REPO_ROOT'):
            env.pop(key, None)
        bash = shutil.which('bash')
        self.assertIsNotNone(bash, 'Bash is required for configured hook tests')
        env.update(PLUGIN_ROOT=ROOT.as_posix(), CLAUDE_PLUGIN_ROOT=ROOT.as_posix(),
                   CODEBUDDY_PLUGIN_ROOT=ROOT.as_posix(), TASKFLOW_GEMINI_ROOT=ROOT.as_posix())
        hosts = dict(HOSTS)
        if os.name == 'nt':
            hosts['copilot-windows'] = HOSTS['copilot']
        with tempfile.TemporaryDirectory(prefix='.replay-', dir=ROOT) as temp:
            for host, (path, event, tool, _) in hosts.items():
                with self.subTest(host=host):
                    repo = pathlib.Path(temp) / host
                    task = repo / 'TaskFlowDocs/2026-12-24-replay'
                    task.mkdir(parents=True)
                    subprocess.run(['git', 'init', '-q', str(repo)], check=True, env=env)
                    (task / 'plan.md').write_text('# Plan\n> Task version: v1\n> Status: planning\n', encoding='utf-8')
                    target = (task / 'prd.md').as_posix()
                    tool_input = {'file_path': target}
                    if tool == 'apply_patch':
                        tool_input = {'command': f'*** Begin Patch\n*** Add File: {target}\n+fixture\n*** End Patch'}
                    payload = json.dumps({'hook_event_name': event, 'cwd': repo.as_posix(),
                                          'session_id': 'replay', 'tool_name': tool, 'tool_input': tool_input})
                    doc = json.loads((ROOT / path).read_text(encoding='utf-8'))
                    command = next(c for c in commands(doc, event, tool, 'powershell' if host == 'copilot-windows' else 'bash') if 'capability-gate' in c)
                    command = command.replace('<TASKFLOW_ROOT>', ROOT.as_posix())
                    if host == 'copilot-windows':
                        command = command.replace('${PLUGIN_ROOT}', ROOT.as_posix())
                    if host == 'dsh':
                        command = command.replace('${CLAUDE_PLUGIN_ROOT}', ROOT.as_posix())
                    def invoke():
                        shell = ['powershell.exe', '-NoProfile', '-NonInteractive', '-Command'] if host == 'copilot-windows' else [bash, '-c']
                        return subprocess.run([*shell, command], input=payload, text=True, encoding='utf-8', cwd=repo,
                                              env=env, capture_output=True, timeout=30, check=True).stdout
                    result = json.loads(invoke())
                    decision = result.get('permissionDecision') if host.startswith('copilot') else (
                        result.get('decision') if host == 'gemini' else result['hookSpecificOutput']['permissionDecision'])
                    self.assertEqual(decision, 'deny')
                    declared_env = dict(env, TASKFLOW_TASK_ID='2026-12-24-replay')
                    subprocess.run([bash, (ROOT / 'hooks/task').as_posix(), 'declared', 'PRD',
                                    '--capability', 'replay:fixture', '--root', repo.as_posix()],
                                   env=declared_env, check=True, capture_output=True, timeout=30)
                    self.assertEqual(invoke(), '')

    def test_configured_diagnostics_execute_without_private_payloads(self):
        env = os.environ.copy()
        bash = shutil.which('bash')
        self.assertIsNotNone(bash, 'Bash is required for configured hook tests')
        env.update(PLUGIN_ROOT=ROOT.as_posix(), CLAUDE_PLUGIN_ROOT=ROOT.as_posix(), CODEBUDDY_PLUGIN_ROOT=ROOT.as_posix(),
                   TASKFLOW_GEMINI_ROOT=ROOT.as_posix())
        hosts = dict(HOSTS)
        if os.name == 'nt':
            hosts['gemini-windows'] = ('hooks/hooks-gemini-windows.json', 'BeforeTool', 'write_file', 'AfterTool')
            hosts['copilot-windows'] = HOSTS['copilot']
        with tempfile.TemporaryDirectory(prefix='.replay-', dir=ROOT) as temp:
            for host, (path, _, _, post) in hosts.items():
                with self.subTest(host=host):
                    repo = pathlib.Path(temp) / host
                    repo.mkdir()
                    subprocess.run(['git', 'init', '-q', str(repo)], check=True, env=env)
                    subprocess.run([bash, (ROOT / 'hooks/diagnostic-log').as_posix(), 'enable'], cwd=repo, check=True, env=env, capture_output=True)
                    doc = json.loads((ROOT / path).read_text(encoding='utf-8'))
                    log = repo / '.git/taskflow/diagnostics/events'
                    events = ['SessionStart']
                    if not host.startswith('copilot'):
                        events.append('BeforeAgent' if host.startswith('gemini') else 'UserPromptSubmit')
                    events.append(post)
                    for expected, event in enumerate(events, 1):
                        command = next(c for c in commands(doc, event, field='powershell' if host == 'copilot-windows' else 'bash') if 'diagnostic-event' in c)
                        command = command.replace('<TASKFLOW_ROOT>', ROOT.as_posix())
                        if host == 'copilot-windows':
                            command = command.replace('${PLUGIN_ROOT}', ROOT.as_posix())
                        if host == 'dsh':
                            command = command.replace('${CLAUDE_PLUGIN_ROOT}', ROOT.as_posix())
                        payload = {'hook_event_name': event, 'cwd': str(repo), 'tool_name': 'Bash',
                                   'prompt': 'synthetic-private-value-4817',
                                   'transcript_path': 'synthetic-private-value-4817',
                                   'tool_input': {'command': 'synthetic-private-value-4817'},
                                   'tool_response': {'llmContent': 'synthetic-private-value-4817'}}
                        shell = ['powershell.exe', '-NoProfile', '-NonInteractive', '-Command'] if host in ('gemini-windows', 'copilot-windows') else [bash, '-c']
                        result = subprocess.run([*shell, command], input=json.dumps(payload), text=True,
                                                cwd=repo, env=env, capture_output=True, timeout=30)
                        self.assertEqual(result.returncode, 0, result.stderr)
                        deadline = time.monotonic() + 30
                        while time.monotonic() < deadline:
                            if log.exists() and len(log.read_text(encoding='utf-8').splitlines()) >= expected:
                                break
                            time.sleep(.1)
                        self.assertTrue(log.exists(), host + ': diagnostic log missing')
                        lines = log.read_text(encoding='utf-8').splitlines()
                        self.assertGreaterEqual(len(lines), expected, host + ': diagnostic event missing')
                        self.assertNotIn('synthetic-private-value-4817', '\n'.join(lines))


if __name__ == '__main__':
    unittest.main()
