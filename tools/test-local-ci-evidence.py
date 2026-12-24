#!/usr/bin/env python3
import importlib.util
import pathlib
import os
import tempfile
import types
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("local_ci", pathlib.Path(__file__).with_name("local-ci-evidence.py"))
local_ci = importlib.util.module_from_spec(spec)
spec.loader.exec_module(local_ci)


class LocalEvidenceTests(unittest.TestCase):
    def test_diagnostics_report_fields_without_exposing_values(self):
        env = {key: key + '-local' for key in local_ci.DIAGNOSTIC_KEYS if key != 'tree'}
        context = local_ci.status_context('core', 'a' * 40, env)
        status = {'context': context, 'state': 'success', 'creator': {'type': 'User', 'login': 'owner'},
                  'description': local_ci.diagnostic('a' * 40, env)}
        message = local_ci.explain_miss([status], 'owner', 'core', 'b' * 40, {**env, 'git': 'git-ci'})
        self.assertEqual(message, 'Owner result differs in: tree, git')
        self.assertNotIn('git-local', status['description'])
        self.assertEqual(local_ci.explain_miss([], 'owner', 'core', 'a' * 40, env), 'No owner result found for this shard.')
        self.assertIn('no comparable', local_ci.explain_miss([{**status, 'description': 'legacy'}], 'owner', 'core', 'a' * 40, env))

    def test_status_is_bound_to_owner_context_and_latest_result(self):
        context = local_ci.status_context("core", "a" * 40, {"os": "Windows", "git": "2.0"})
        good = {"context": context, "state": "success", "creator": {"login": "owner", "type": "User"}}
        self.assertTrue(local_ci.status_allows([good], "owner", context))
        self.assertFalse(local_ci.status_allows([good], "other", context))
        self.assertFalse(local_ci.status_allows([good], "owner", context + "x"))
        self.assertFalse(local_ci.status_allows([{**good, "state": "failure"}, good], "owner", context))
        self.assertFalse(local_ci.status_allows([{**good, "creator": {"login": "owner", "type": "Bot"}}], "owner", context))
        self.assertFalse(local_ci.status_allows([{**good, "creator": {"login": "other", "type": "User"}}, good], "owner", context))
        self.assertFalse(local_ci.status_allows([], "owner", context))

    def test_context_changes_with_tree_shard_or_environment(self):
        env = {"os": "Windows", "git": "2.0"}
        base = local_ci.status_context("core", "a" * 40, env)
        self.assertNotEqual(base, local_ci.status_context("remote", "a" * 40, env))
        self.assertNotEqual(base, local_ci.status_context("core", "b" * 40, env))
        self.assertNotEqual(base, local_ci.status_context("core", "a" * 40, {**env, "git": "2.1"}))
        with self.assertRaises(ValueError):
            local_ci.status_context("unknown", "a" * 40, env)

    def test_dirty_checkout_and_changed_head_are_rejected(self):
        with patch.object(local_ci, "git", side_effect=["a" * 40, " M file\n"]):
            with self.assertRaises(ValueError):
                local_ci.clean_head()
        with patch.object(local_ci, "git", side_effect=["a" * 40, ""]):
            self.assertEqual(local_ci.clean_head(), "a" * 40)

    def test_verify_requires_matching_tree_environment_and_owner_status(self):
        env = {"system": "Windows", "git": "2"}
        context = local_ci.status_context("core", "b" * 40, env)
        good = {"context": context, "state": "success", "creator": {"login": "owner", "type": "User"}}
        info = {"owner": {"login": "owner", "type": "User"}}
        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/project", "TASKFLOW_CI_HEAD": "a" * 40}), \
             patch.object(local_ci, "git", return_value="b" * 40), \
             patch.object(local_ci, "windows_environment", return_value=env), \
             patch.object(local_ci, "api", side_effect=[info, [good]]):
            self.assertTrue(local_ci.verify("core"))
        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/project", "TASKFLOW_CI_HEAD": "a" * 40}), \
             patch.object(local_ci, "git", return_value="c" * 40), \
             patch.object(local_ci, "windows_environment", return_value=env), \
             patch.object(local_ci, "api", side_effect=[info, [good]]):
            self.assertFalse(local_ci.verify("core"))
        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/project", "TASKFLOW_CI_HEAD": "a" * 40}), \
             patch.object(local_ci, "api", return_value={"owner": {"type": "Organization"}}):
            with self.assertRaises(ValueError):
                local_ci.verify("core")

    def test_publish_rejects_wrong_environment_before_github_access(self):
        recorded = '{"head":"' + "a" * 40 + '","tree":"' + "b" * 40 + '","environment":{"git":"old"}}'
        with patch.object(local_ci, "clean_head", return_value="a" * 40), \
             patch.object(local_ci, "git", return_value="b" * 40), \
             patch.object(local_ci, "windows_environment", return_value={"git": "new"}), \
             patch.object(local_ci, "evidence_path") as path, \
             patch.object(local_ci, "api") as api:
            path.return_value.read_text.return_value = recorded
            with self.assertRaises(ValueError):
                local_ci.publish_local("core")
            api.assert_not_called()

    def test_run_then_owner_publish_and_failed_rerun_invalidates_local_record(self):
        head, tree = "a" * 40, "b" * 40
        environment = {key: key + '-version' for key in local_ci.DIAGNOSTIC_KEYS if key != 'tree'}
        with tempfile.TemporaryDirectory(dir=pathlib.Path(__file__).resolve().parent.parent) as temp:
            def git(*args):
                return tree if args == ("rev-parse", "HEAD^{tree}") else temp
            with patch.object(local_ci, "clean_head", return_value=head), \
                 patch.object(local_ci, "git", side_effect=git), \
                 patch.object(local_ci, "windows_environment", return_value=environment), \
                 patch.dict(os.environ, {"TASKFLOW_STDIN_SELFCHECK": "1"}), \
                 patch.object(local_ci.subprocess, "run", return_value=types.SimpleNamespace(returncode=0)) as run:
                local_ci.run_local("core")
                init_call, test_call = run.call_args_list[:2]
                runner = pathlib.Path(init_call.args[0][-1])
                fixture = runner.parent
                self.assertEqual(init_call.args[0][:3], ["git", "init", "-q"])
                self.assertEqual(fixture.parent, pathlib.Path(temp).resolve())
                self.assertTrue(fixture.name.startswith(".t"))
                self.assertEqual(test_call.kwargs["cwd"], runner)
                self.assertEqual(test_call.kwargs["env"]["TASKFLOW_REPO_ROOT"], str(runner))
                self.assertEqual(test_call.kwargs["env"]["TEMP"], str(fixture / "s"))
                self.assertEqual(test_call.kwargs["env"]["GIT_CEILING_DIRECTORIES"], str(fixture / "s"))
                self.assertNotIn("TASKFLOW_STDIN_SELFCHECK", test_call.kwargs["env"])
                self.assertEqual(test_call.kwargs["env"]["CODEX_HOME"], str(fixture / "codex"))
                self.assertTrue(local_ci.evidence_path("core", head).is_file())
                with patch.object(local_ci, "command", return_value='{"nameWithOwner":"owner/repo"}'), \
                     patch.object(local_ci, "api", side_effect=[{"owner": {"type": "User", "login": "owner"}}, {"login": "owner"}, {"sha": head}]), \
                     patch.object(local_ci, "publish") as publish:
                    local_ci.publish_local("core")
                    self.assertEqual(publish.call_args.args[-1], "success")
                with patch.object(local_ci.subprocess, "run", return_value=types.SimpleNamespace(returncode=1)):
                    with patch.object(local_ci, "publish") as invalidate:
                        with self.assertRaises(ValueError):
                            local_ci.run_local("core")
                        self.assertEqual(invalidate.call_args.args[-1], "pending")
                self.assertFalse(local_ci.evidence_path("core", head).exists())


if __name__ == "__main__":
    unittest.main()
