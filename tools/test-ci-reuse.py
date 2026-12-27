#!/usr/bin/env python3
import importlib.util
import io
import json
import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import mock_open, patch
import zipfile

spec = importlib.util.spec_from_file_location("ci_reuse", pathlib.Path(__file__).with_name("ci-reuse.py"))
reuse = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reuse)

OLD, HEAD, BASE = "a" * 40, "b" * 40, "c" * 40
CURRENT = {"repo": "owner/repo", "pr": "12", "base": BASE, "head": HEAD, "run": "20"}
CANDIDATE = {"id": 19, "head_sha": OLD, "event": "pull_request", "status": "completed", "conclusion": "success",
             "head_repository": {"full_name": "owner/repo"}, "html_url": "https://example.invalid/run/19"}
META = {"repo": "owner/repo", "pr": "12", "base": BASE, "head": OLD, "run": "19"}
ARTIFACT = {"id": 1, "name": "taskflow-ci-19", "expired": False, "size_in_bytes": 200}
DOCS = b"TaskFlowDocs/2026-11-10-demo/plan.md\0"


class ReuseTests(unittest.TestCase):
    def test_windows_fixture_partition_preserves_all_fixture_names(self):
        text = (pathlib.Path(__file__).parent.parent / 'hooks/smoke-test-windows.ps1').read_text(encoding='ascii')
        groups = {}
        for line in text.splitlines():
            if '$fixtureTests += @(' in line:
                name = 'a' if "'fixtures-a'" in line else 'b'
                groups[name] = set(re.findall(r"'((?:test-)[^']+)'", line))
                self.assertIn("'all', 'fixtures'", line)
        self.assertEqual(set(groups), {'a', 'b'})
        self.assertFalse(groups['a'] & groups['b'])
        self.assertEqual(groups['a'] | groups['b'], {
            'test-ledger-lock', 'test-reuse-worktree', 'test-project-scope', 'test-project-workspace',
            'test-recurring-tasks', 'test-recurring-schedule', 'test-repository-rule-checks',
            'test-repository-assets', 'test-version-baseline', 'test-version-inheritance', 'test-research-evidence',
        })

    def test_local_impact_uses_ci_classifier_and_fails_closed(self):
        output = io.StringIO()
        with patch.object(reuse.sys, "argv", ["ci-reuse.py", "impact", "origin/main"]), \
             patch.object(reuse, "run", side_effect=[b"hooks/a\0", b"new file\0", b"smoke=true\nrelease=false\nevals=false\n"]) as run, \
             patch("sys.stdout", output):
            reuse.main()
        self.assertEqual(run.call_args.args, ("bash", "tools/workflow-affected", "hooks/a", "new file"))
        self.assertIn("release=false", output.getvalue())
        output = io.StringIO()
        with patch.object(reuse.sys, "argv", ["ci-reuse.py", "impact", "missing"]), \
             patch.object(reuse, "run", side_effect=OSError("missing")), patch("sys.stdout", output):
            reuse.main()
        self.assertIn("smoke=true\nrelease=true\nevals=true", output.getvalue())

    def test_local_windows_core_impact_includes_untracked_and_fails_closed(self):
        for tracked, untracked, expected in (
            (b"", b"", "windows-core=unchanged"),
            (b"hooks/test-host-parity\0", b"", "windows-core=unchanged"),
            (b"hooks/test-host-parity\0", b"hooks/new-hook\0", "windows-core=run"),
            (b"hooks/session-start\0", b"", "windows-core=run"),
        ):
            output = io.StringIO()
            with self.subTest(tracked=tracked, untracked=untracked), patch.object(reuse.sys, "argv", ["ci-reuse.py", "windows-core-impact", "origin/main"]), patch.object(reuse, "run", side_effect=[tracked, untracked]), patch("sys.stdout", output):
                reuse.main()
            self.assertIn(expected, output.getvalue())
            self.assertIn("not a test result", output.getvalue())
        output = io.StringIO()
        with patch.object(reuse.sys, "argv", ["ci-reuse.py", "windows-core-impact", "missing"]), patch.object(reuse, "run", side_effect=OSError("offline")), patch("sys.stdout", output):
            reuse.main()
        self.assertIn("windows-core=run", output.getvalue())

    def test_windows_core_reuse_requires_verified_executed_job(self):
        job = {"name": "smoke-windows-core", "head_sha": OLD, "status": "completed", "conclusion": "success"}
        def command(*args):
            if "--name-only" in args:
                return b"hooks/test-host-parity\0"
            return b""
        for jobs, metadata, expected in (
            ([job], META, True),
            ([], META, False),
            ([{**job, "conclusion": "skipped"}], META, False),
            ([{**job, "conclusion": "failure"}], META, False),
            ([{**job, "head_sha": HEAD}], META, False),
            ([job, job], META, False),
            ([job], {**META, "base": "f" * 40}, False),
            ([job], {**META, "pr": "99"}, False),
            ([{**job, "status": "in_progress", "conclusion": None}], META, False),
        ):
            def api(path):
                if "/workflows/" in path:
                    return {"workflow_runs": [CANDIDATE]}
                if "/artifacts?" in path:
                    return {"artifacts": [ARTIFACT]}
                return {"jobs": jobs, "total_count": len(jobs)}
            with self.subTest(jobs=jobs, metadata=metadata), patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=command), patch.object(reuse, "metadata_from_artifact", return_value=metadata):
                self.assertEqual(reuse.find_reusable_windows_core(CURRENT)[0], expected)
        with patch.object(reuse, "api", side_effect=OSError("offline")):
            with self.assertRaises(OSError):
                reuse.find_reusable_windows_core(CURRENT)
        written = mock_open()
        with patch.object(reuse.sys, "argv", ["ci-reuse.py", "windows-core"]), patch.object(reuse, "context", return_value=CURRENT), patch.object(reuse, "find_reusable_windows_core", side_effect=OSError("offline")), patch.dict(reuse.os.environ, {"GITHUB_OUTPUT": "out"}), patch("builtins.open", written), patch("sys.stdout", new_callable=io.StringIO):
            reuse.main()
            written().write.assert_called_once_with("reuse_windows_core=false\n")

    def test_windows_core_change_boundary_is_conservative(self):
        cases = {
            b"hooks/test-host-parity\0": True,
            b"hooks/test-diagnostic-log\0": True,
            b"hooks/test-host-parity\0TaskFlowDocs/2026-12-24-example/plan.md\0": True,
            b"hooks/test-environment-context\0": False,
            b"hooks/test-release-write-gate\0": False,
            b"hooks/session-start\0": False,
            b"hooks/smoke-test-windows.ps1\0": False,
            b".github/workflows/hooks.yml\0": False,
            b"TaskFlowDocs/todo.md\0": False,
            b"hooks/test-host-parity": False,
            b"": False,
        }
        for paths, expected in cases.items():
            with self.subTest(paths=paths), patch.object(reuse, "run", return_value=paths):
                self.assertEqual(reuse.windows_core_inputs_unchanged(OLD, HEAD), expected)

    def test_windows_fixture_shard_is_required_for_smoke_reuse(self):
        required = reuse.JOBS["smoke"]
        self.assertIn("smoke-windows-remote", required)
        self.assertIn("smoke-windows-fixtures-a", required)
        self.assertIn("smoke-windows-fixtures-b", required)
        jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success"} for name in required]
        self.assertTrue(all(name in reuse.successful_jobs(jobs, OLD) for name in required))
        for shard in ("smoke-windows-fixtures-a", "smoke-windows-fixtures-b", "smoke-windows-remote"):
            for conclusion in (None, "failure", "skipped", "cancelled"):
                changed = [job for job in jobs if job["name"] != shard]
                if conclusion is not None:
                    changed.append({"name": shard, "head_sha": OLD, "status": "completed", "conclusion": conclusion})
                self.assertFalse(all(name in reuse.successful_jobs(changed, OLD) for name in required))

    def test_replay_paths_trigger_smoke(self):
        classifier = pathlib.Path(__file__).with_name("workflow-affected")
        for path in (".copilot-plugin/com.github.copilot/hooks/hooks.json", "hooks/test-diagnostic-log", "hooks/test-host-parity",
                     "hooks/test-agent-replay", "hooks/diagnostic-event", "hooks/hooks-gemini.json",
                     "hooks/hooks-gemini-windows.json", "tools/test-agent-replay-config.py"):
            with self.subTest(path=path):
                output = subprocess.run([shutil.which("bash"), classifier.as_posix(), path], check=True, capture_output=True, text=True).stdout
                self.assertIn("smoke=true", output.splitlines())

    def test_merge_push_requires_exact_merge_and_identical_tree(self):
        pr = {"number": 12, "merged_at": "2026-01-01", "merge_commit_sha": HEAD,
              "base": {"sha": BASE}, "head": {"sha": OLD, "repo": {"full_name": "owner/repo"}}}
        expected = {"smoke": True, "release": False, "evals": True}
        def command(*args):
            if "rev-list" in args:
                return (HEAD + " " + BASE + " " + OLD + "\n").encode()
            return (("d" * 40) + "\n").encode() if "rev-parse" in args else b""
        with patch.object(reuse, "run", side_effect=command), patch.object(reuse, "api", return_value=[pr]), patch.object(
            reuse, "find_reusable", return_value=(expected, "source")
        ):
            self.assertEqual(reuse.reusable_merge_push("owner/repo", BASE, HEAD), (expected, "source"))
        for modified in ({"merged_at": None}, {"merge_commit_sha": OLD}, {"base": {"sha": OLD}},
                         {"head": {"sha": OLD, "repo": {"full_name": "other/repo"}}}):
            with patch.object(reuse, "run", side_effect=command), patch.object(reuse, "api", return_value=[{**pr, **modified}]):
                self.assertFalse(any(reuse.reusable_merge_push("owner/repo", BASE, HEAD)[0].values()))
        def conflict(*args):
            if "rev-list" in args:
                return command(*args)
            raise subprocess.CalledProcessError(1, "git diff")
        with patch.object(reuse, "run", side_effect=conflict), patch.object(reuse, "api", return_value=[pr]):
            self.assertFalse(any(reuse.reusable_merge_push("owner/repo", BASE, HEAD)[0].values()))
        with patch.object(reuse, "run", return_value=(HEAD + " " + BASE + "\n").encode()):
            self.assertFalse(any(reuse.reusable_merge_push("owner/repo", BASE, HEAD)[0].values()))

    def test_merge_reuses_only_executed_jobs_on_the_trusted_checkout_tree(self):
        tree = "d" * 40
        pr = {"number": 12, "merged_at": "2026-01-01", "merge_commit_sha": HEAD,
              "base": {"sha": BASE}, "head": {"sha": OLD, "repo": {"full_name": "owner/repo"}}}
        names = {
            "smoke (ubuntu-latest)": "Run bash smoke tests",
            "smoke (macos-latest)": "Run bash smoke tests",
            "smoke-windows-core": "Run Windows core tests",
            "smoke-windows-fixtures-a": "Run Windows fixture tests A",
            "smoke-windows-fixtures-b": "Run Windows fixture tests B",
            "smoke-windows-remote": "Run Windows remote Todo tests",
            "release": "Check release version consistency",
            "evals": "Run evals",
        }
        for case in ("identical", "different", "missing", "changed-workflow", "skipped", "failed", "unexecuted"):
            with self.subTest(case=case):
                meta = dict(META)
                if case != "missing":
                    meta["tree"] = tree if case != "different" else "f" * 40
                jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success",
                         "steps": [{"name": step, "status": "completed", "conclusion": "success"}]}
                        for name, step in names.items()]
                if case in ("skipped", "failed"):
                    jobs[1]["conclusion"] = "skipped" if case == "skipped" else "failure"
                if case == "unexecuted":
                    jobs[1]["steps"][0]["conclusion"] = "skipped"

                def command(*args):
                    if "rev-list" in args:
                        return f"{HEAD} {BASE} {OLD}\n".encode()
                    if "rev-parse" in args:
                        return f"{tree}\n".encode()
                    if "tools/ci-reuse.py" in args or (
                        case == "changed-workflow" and ".github/workflows/hooks.yml" in args
                    ):
                        raise subprocess.CalledProcessError(1, args)
                    return b""

                def api(path):
                    if path.endswith("/pulls"):
                        return [pr]
                    if "/workflows/" in path:
                        return {"workflow_runs": [CANDIDATE]}
                    if "/artifacts?" in path:
                        return {"artifacts": [ARTIFACT]}
                    if "/jobs?" in path:
                        return {"jobs": jobs, "total_count": len(jobs)}
                    self.fail(f"Unexpected API path: {path}")

                with patch.object(reuse, "run", side_effect=command), patch.object(reuse, "api", side_effect=api), \
                        patch.object(reuse, "metadata_from_artifact", return_value=meta):
                    reused, _ = reuse.reusable_merge_push("owner/repo", BASE, HEAD)
                valid_tree = case not in ("different", "missing", "changed-workflow")
                self.assertEqual(reused, {"smoke": case == "identical", "release": False, "evals": valid_tree})

    def test_release_push_reuses_only_proven_jobs_and_fails_closed(self):
        candidate = {"id": 19, "event": "push", "head_branch": "main", "head_sha": OLD,
                     "status": "completed", "conclusion": "success", "html_url": "https://example.invalid/19"}
        jobs = [{"name": n, "head_sha": OLD, "status": "completed", "conclusion": "success"}
                for n in reuse.JOBS["smoke"] + reuse.JOBS["evals"]]
        def api(path):
            return {"workflow_runs": [candidate]} if "/workflows/" in path else {"jobs": jobs, "total_count": len(jobs)}
        def command(*args):
            return (HEAD + " " + OLD + "\n").encode() if "rev-list" in args else b"CHANGELOG.md\0package.json\0.copilot-plugin/plugin.json\0.gemini-plugin/gemini-extension.json\0"
        with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=command):
            result, _ = reuse.reusable_release_push("owner/repo", OLD, HEAD)
            self.assertEqual(result, {"smoke": True, "release": False, "evals": True})
        for paths in (b"hooks/task\0", b"CHANGELOG.md\0hooks/task\0", b"", b"\xff\0"):
            with self.subTest(paths=paths), patch.object(reuse, "api", side_effect=api), patch.object(
                reuse, "run", side_effect=lambda *args: (HEAD + " " + OLD + "\n").encode() if "rev-list" in args else paths
            ):
                self.assertFalse(any(reuse.reusable_release_push("owner/repo", OLD, HEAD)[0].values()))
        with patch.object(reuse, "api", side_effect=OSError("offline")), patch.object(reuse, "run", side_effect=command):
            self.assertFalse(any(reuse.reusable_release_push("owner/repo", OLD, HEAD)[0].values()))
        incomplete = lambda path: ({"workflow_runs": [candidate]} if "/workflows/" in path
                                   else {"jobs": jobs, "total_count": len(jobs) + 1})
        with patch.object(reuse, "api", side_effect=incomplete), patch.object(reuse, "run", side_effect=command):
            self.assertFalse(any(reuse.reusable_release_push("owner/repo", OLD, HEAD)[0].values()))
        skipped = [{**j, "conclusion": "skipped"} if j["name"] == "smoke-windows-core" else j for j in jobs]
        def api_skipped(path):
            return {"workflow_runs": [candidate]} if "/workflows/" in path else {"jobs": skipped, "total_count": len(skipped)}
        with patch.object(reuse, "api", side_effect=api_skipped), patch.object(reuse, "run", side_effect=command):
            result, _ = reuse.reusable_release_push("owner/repo", OLD, HEAD)
            self.assertFalse(result["smoke"])
            self.assertTrue(result["evals"])
        with patch.object(reuse, "run", return_value=(HEAD + " " + OLD + " " + BASE + "\n").encode()):
            self.assertFalse(any(reuse.reusable_release_push("owner/repo", OLD, HEAD)[0].values()))

    def test_push_baseline_requires_exact_completed_success(self):
        good = {"event": "push", "head_branch": "main", "head_sha": OLD,
                "status": "completed", "conclusion": "success"}
        self.assertTrue(reuse.trusted_main_baseline(good, OLD))
        for override in ({"head_sha": HEAD}, {"event": "pull_request"},
                         {"head_branch": "other"}, {"status": "in_progress"},
                         {"conclusion": "failure"}, {"conclusion": "skipped"}):
            self.assertFalse(reuse.trusted_main_baseline({**good, **override}, OLD))

    def test_only_task_markdown_is_eligible(self):
        self.assertTrue(reuse.docs_only(DOCS))
        for paths in (b"", b"TaskFlowDocs/todo.md\0", b"hooks/task\0", b"TaskFlowDocs/2026-11-10-demo/code.py\0", DOCS + b"hooks/task\0", b"\xff\0"):
            self.assertFalse(reuse.docs_only(paths))

    def test_identity_and_base_must_match(self):
        self.assertTrue(reuse.metadata_matches(META, CANDIDATE, CURRENT))
        for changes in ({"base": "d" * 40}, {"pr": "13"}, {"repo": "other/repo"}, {"head": "d" * 40}, {"run": "18"}):
            self.assertFalse(reuse.metadata_matches({**META, **changes}, CANDIDATE, CURRENT))
        self.assertFalse(reuse.metadata_matches(META, {**CANDIDATE, "head_repository": None}, CURRENT))
        self.assertFalse(reuse.metadata_matches(META, {**CANDIDATE, "status": "in_progress"}, CURRENT))

    def test_skipped_failed_and_duplicate_jobs_are_not_success(self):
        jobs = [{"name": "evals", "head_sha": OLD, "status": "completed", "conclusion": "skipped"},
                {"name": "release", "head_sha": OLD, "status": "completed", "conclusion": "success"},
                {"name": "release", "head_sha": OLD, "status": "completed", "conclusion": "failure"},
                {"name": "other", "head_sha": HEAD, "status": "completed", "conclusion": "success"}]
        self.assertEqual(reuse.successful_jobs(jobs, OLD), set())

    def test_release_checkout_fingerprint_tracks_tag_and_branch(self):
        bash = shutil.which("bash")
        self.assertIsNotNone(bash)
        root = pathlib.Path(__file__).resolve().parent.parent
        inputs = (
            ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".codebuddy-plugin/plugin.json",
            ".copilot-plugin/plugin.json", ".gemini-plugin/gemini-extension.json", "package.json",
            ".claude-plugin/marketplace.json", ".codebuddy-plugin/marketplace.json",
            "CHANGELOG.md", "README.md", "README.zh-CN.md",
        )
        with tempfile.TemporaryDirectory(prefix="taskflow-release-refs-") as temp:
            repo = pathlib.Path(temp)
            for name in inputs:
                target = repo / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(root / name, target)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args],
                    cwd=repo, text=True, stderr=subprocess.PIPE,
                ).strip()

            command = [bash, (root / "hooks/release-check").as_posix(), "--ci-inputs", repo.as_posix()]
            git("init", "-q")
            git("add", ".")
            git("commit", "-qm", "fixture")
            tag = "v" + json.loads((repo / inputs[0]).read_text(encoding="utf-8"))["version"]
            self.assertNotEqual(subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode, 0)
            git("tag", "-a", tag, "-m", "first annotation")
            original = subprocess.check_output(command)
            git("branch", tag)
            self.assertNotEqual(subprocess.check_output(command), original)
            git("branch", "-d", tag)
            self.assertEqual(subprocess.check_output(command), original)
            git("tag", "-f", "-a", tag, "-m", "different annotation")
            self.assertNotEqual(subprocess.check_output(command), original)
            catalog = repo / ".claude-plugin/marketplace.json"
            data = json.loads(catalog.read_text(encoding="utf-8"))
            data["plugins"][0]["source"]["sha"] = git("rev-parse", "HEAD")
            catalog.write_text(json.dumps(data, indent=2), encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "legacy pin")
            self.assertNotEqual(subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode, 0)

    def test_release_check_reuses_only_verified_equal_git_inputs(self):
        tree = "d" * 40
        candidate = {**CANDIDATE, "run_attempt": 2}
        snapshot = f"{tree}\nrefs/tags/v1.3.15 {'e' * 40}\n"
        evidence = {"name": "taskflow-release-ci-19-2", "id": 2}
        job = {"name": "release", "head_sha": OLD, "status": "completed", "conclusion": "success"}
        for case in ("same", "different-ref", "missing", "old-attempt", "changed-checker", "not-run", "unconfirmed"):
            with self.subTest(case=case):
                job["steps"] = [
                    {"name": "Check release version consistency", "status": "completed",
                     "conclusion": "skipped" if case == "not-run" else "success"},
                    {"name": "Confirm release input artifact", "status": "completed",
                     "conclusion": "skipped" if case == "unconfirmed" else "success"},
                ]
                release_artifact = {**evidence, "name": "taskflow-release-ci-19-1"} if case == "old-attempt" else evidence
                artifacts = [ARTIFACT] if case == "missing" else [ARTIFACT, release_artifact]

                def api(path):
                    if "/workflows/" in path:
                        return {"workflow_runs": [candidate]}
                    if "/artifacts?" in path:
                        return {"artifacts": artifacts}
                    return {"jobs": [job], "total_count": 1}

                def command(*args):
                    if "hooks/release-check" in args:
                        if case == "changed-checker" and args[0] == "git":
                            raise subprocess.CalledProcessError(1, args)
                        if args[0] == "bash":
                            return (snapshot + "refs/heads/v1.3.15 changed\n" if case == "different-ref" else snapshot).encode()
                    return b""

                def artifact(_, item):
                    return {"inputs": snapshot} if item["id"] == 2 else {**META, "tree": tree}

                with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=command), \
                        patch.object(reuse, "metadata_from_artifact", side_effect=artifact):
                    result, _ = reuse.find_reusable({**CURRENT, "head": OLD}, tested_tree=tree)
                self.assertEqual(result.get("release", False), case == "same")

    def test_valid_run_reuses_only_executed_jobs(self):
        jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success"} for name in reuse.JOBS["smoke"] + reuse.JOBS["evals"]]
        jobs.append({"name": "release", "head_sha": OLD, "status": "completed", "conclusion": "success"})
        def api(path):
            if "/workflows/" in path:
                return {"workflow_runs": [CANDIDATE]}
            if "/artifacts?" in path:
                return {"artifacts": [ARTIFACT]}
            return {"jobs": jobs, "total_count": len(jobs)}
        def command(*args):
            if args[1] == "diff":
                if "--quiet" in args:
                    return b""
                self.assertIn("--no-renames", args)
                return DOCS
            return b""
        with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=command), patch.object(reuse, "metadata_from_artifact", return_value=META):
            result, source = reuse.find_reusable(CURRENT)
        self.assertEqual(result, {"smoke": True, "release": False, "evals": True})
        self.assertEqual(source, CANDIDATE["html_url"])

    def test_reuses_only_archived_todo_entries_with_matching_task_files(self):
        todo = b"TaskFlowDocs/todo.md"
        task = b"TaskFlowDocs/2026-12-12-example"
        archived = task.replace(b"TaskFlowDocs/", b"TaskFlowDocs/achieved/")
        removed = [task + b"/plan.md", task + b"/prd.md"]
        added = [archived + b"/plan.md", archived + b"/prd.md"]
        paths = b"\0".join([todo, *removed, *added, b""])
        template = b"# Todo\n\n## Item template\noriginal template\n\n## Items\n\n"
        entry = b"## Example\n\n- ID: TF-20261212-a1b2c3\n- Status: in_progress\n- Goal: Fix example\n- Task: " + bytes([96]) + task + b"/" + bytes([96]) + b"\n"
        closed = (entry.replace(b"in_progress", b"done").replace(task, archived)
                  + "- Next action: None — completed and archived.\n".encode())
        unchanged = b"\n## Other entry\n\n- ID: TF-20261212-123abc\n- Status: inbox\n"
        before = template + entry + unchanged
        after = template + closed + unchanged
        promoted = before.replace(b'- Status: in_progress', b'- Status: promoted\n- Priority: normal\n- Owner: Unknown\n- Source: direct user request')
        self.assertTrue(reuse.archived_entries_only(promoted, after, set(removed), set(added)))
        self.assertFalse(reuse.archived_entries_only(promoted.replace(b'promoted', b'blocked'), after, set(removed), set(added)))
        self.assertFalse(reuse.archived_entries_only(promoted, after.replace(b'Fix example', b'Changed goal'), set(removed), set(added)))
        self.assertFalse(reuse.archived_entries_only(promoted, after, set(removed), set(added[:-1])))
        jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success"}
                for name in reuse.JOBS["smoke"]]

        def api(path):
            if "/workflows/" in path:
                return {"workflow_runs": [CANDIDATE]}
            if "/artifacts?" in path:
                return {"artifacts": [ARTIFACT]}
            return {"jobs": jobs, "total_count": len(jobs)}

        def command(*args):
            if args[1] == "show":
                return before if args[2].startswith(OLD) else current_todo
            if args[1] == "diff" and "--name-only" in args:
                if "--diff-filter=D" in args:
                    return b"\0".join([*removed, b""])
                if "--diff-filter=A" in args:
                    return b"\0".join([*current_added, b""])
                return paths
            return b""

        scenarios = (
            ("archive", after, added, True),
            ("template", after.replace(b"original template", b"changed template"), added, False),
            ("ordinary todo", before.replace(b"Fix example", b"Different goal"), added, False),
            ("unrelated edit", after.replace(b"Other entry", b"Changed entry"), added, False),
            ("documents absent", after, [], False),
        )
        for name, current_todo, current_added, expected in scenarios:
            with self.subTest(name=name), patch.object(reuse, "api", side_effect=api), patch.object(
                reuse, "run", side_effect=command
            ), patch.object(reuse, "metadata_from_artifact", return_value=META):
                result, _ = reuse.find_reusable(CURRENT)
                self.assertEqual(result["smoke"], expected)

    def test_force_push_nonancestor_and_unavailable_api_fail_closed(self):
        with patch.object(reuse, "api", return_value={"workflow_runs": [CANDIDATE]}), patch.object(reuse, "run", side_effect=subprocess.CalledProcessError(1, "git")):
            result, source = reuse.find_reusable(CURRENT)
        self.assertFalse(any(result.values()))
        self.assertEqual(source, "")

    def test_skipped_followup_does_not_hide_earlier_success(self):
        earlier = {**CANDIDATE, "id": 18, "html_url": "https://example.invalid/run/18"}
        jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success"} for name in reuse.JOBS["smoke"]]
        def api(path):
            if "/workflows/" in path:
                return {"workflow_runs": [CANDIDATE, earlier]}
            if "/artifacts?" in path:
                number = 19 if "/19/" in path else 18
                return {"artifacts": [{**ARTIFACT, "id": number, "name": f"taskflow-ci-{number}"}]}
            return {"jobs": [] if "/19/" in path else jobs, "total_count": 0 if "/19/" in path else len(jobs)}
        def metadata(repo, artifact):
            return {**META, "run": str(artifact["id"])}
        with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=lambda *a: DOCS if "--name-only" in a else b""), patch.object(reuse, "metadata_from_artifact", side_effect=metadata):
            result, source = reuse.find_reusable(CURRENT)
        self.assertTrue(result["smoke"])
        self.assertEqual(source, earlier["html_url"])

    def test_modified_metadata_writer_and_incomplete_jobs_fail_closed(self):
        def api(path):
            if "/workflows/" in path:
                return {"workflow_runs": [CANDIDATE]}
            if "/artifacts?" in path:
                return {"artifacts": [ARTIFACT]}
            return {"jobs": [], "total_count": 1}
        def command(*args):
            if "--quiet" in args:
                raise subprocess.CalledProcessError(1, "git diff")
            return DOCS if args[1] == "diff" else b""
        with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=command):
            result, _ = reuse.find_reusable(CURRENT)
        self.assertFalse(any(result.values()))
        with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=lambda *a: DOCS if "--name-only" in a else b""), patch.object(reuse, "metadata_from_artifact", return_value=META):
            result, _ = reuse.find_reusable(CURRENT)
        self.assertFalse(any(result.values()))

    def test_classifier_change_reuses_only_actual_successful_jobs(self):
        names = [name for group in reuse.JOBS.values() for name in group]
        jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success"}
                for name in names]
        def api(path):
            if "/workflows/" in path:
                return {"workflow_runs": [CANDIDATE]}
            if "/artifacts?" in path:
                return {"artifacts": [ARTIFACT]}
            return {"jobs": jobs, "total_count": len(jobs)}
        def command(*args):
            if "--quiet" in args:
                self.assertNotIn("tools/workflow-affected", args)
                self.assertIn(".github/workflows/hooks.yml", args)
                self.assertIn("tools/ci-reuse.py", args)
            return DOCS if "--name-only" in args else b""
        with patch.object(reuse, "api", side_effect=api), patch.object(reuse, "run", side_effect=command), patch.object(reuse, "metadata_from_artifact", return_value=META):
            self.assertEqual(reuse.find_reusable(CURRENT)[0], {"smoke": True, "release": False, "evals": True})
            jobs[0]["conclusion"] = "skipped"
            self.assertFalse(reuse.find_reusable(CURRENT)[0]["smoke"])

    def test_artifact_rejects_extra_files_and_expired(self):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("metadata.json", "{}")
            z.writestr("../escape", "ignored")
        with patch.object(reuse, "run", return_value=archive.getvalue()):
            with self.assertRaises(ValueError):
                reuse.metadata_from_artifact("owner/repo", ARTIFACT)
            with self.assertRaises(ValueError):
                reuse.metadata_from_artifact("owner/repo", {**ARTIFACT, "expired": True})

    def test_reads_only_valid_metadata_artifact(self):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("metadata.json", json.dumps(META))
        with patch.object(reuse, "run", return_value=archive.getvalue()):
            self.assertEqual(reuse.metadata_from_artifact("owner/repo", ARTIFACT), META)

    def test_main_api_failure_writes_false_outputs(self):
        output = mock_open()
        with patch.object(reuse, "context", return_value=CURRENT), patch.object(reuse, "find_reusable", side_effect=subprocess.CalledProcessError(1, "gh")), patch("builtins.open", output), patch.dict(reuse.os.environ, {"GITHUB_OUTPUT": "output"}), patch.object(reuse.sys, "argv", ["ci-reuse.py"]):
            reuse.main()
        writes = "".join(call.args[0] for call in output().write.call_args_list)
        self.assertEqual(writes, "reuse_smoke=false\nreuse_release=false\nreuse_evals=false\n")

    def test_lookup_budget_stops_slow_checks(self):
        with patch.object(reuse.time, "monotonic", return_value=reuse.DEADLINE + 1):
            with self.assertRaises(subprocess.TimeoutExpired):
                reuse.run("git", "status")


if __name__ == "__main__":
    unittest.main()
