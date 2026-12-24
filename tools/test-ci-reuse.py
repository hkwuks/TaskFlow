#!/usr/bin/env python3
import importlib.util
import io
import json
import pathlib
import shutil
import subprocess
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
    def test_copilot_replay_paths_trigger_smoke(self):
        classifier = pathlib.Path(__file__).with_name("workflow-affected")
        for path in ("hooks/hooks-copilot.json", "hooks/test-diagnostic-log", "hooks/test-host-parity"):
            with self.subTest(path=path):
                output = subprocess.run([shutil.which("bash"), classifier.as_posix(), path], check=True, capture_output=True, text=True).stdout
                self.assertIn("smoke=true", output.splitlines())

    def test_merge_push_requires_exact_merge_and_identical_tree(self):
        pr = {"number": 12, "merged_at": "2026-01-01", "merge_commit_sha": HEAD,
              "base": {"sha": BASE}, "head": {"sha": OLD, "repo": {"full_name": "owner/repo"}}}
        expected = {"smoke": True, "release": True, "evals": True}
        def command(*args):
            return (HEAD + " " + BASE + " " + OLD + "\n").encode() if "rev-list" in args else b""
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

    def test_release_push_reuses_only_proven_jobs_and_fails_closed(self):
        candidate = {"id": 19, "event": "push", "head_branch": "main", "head_sha": OLD,
                     "status": "completed", "conclusion": "success", "html_url": "https://example.invalid/19"}
        jobs = [{"name": n, "head_sha": OLD, "status": "completed", "conclusion": "success"}
                for n in reuse.JOBS["smoke"] + reuse.JOBS["evals"]]
        def api(path):
            return {"workflow_runs": [candidate]} if "/workflows/" in path else {"jobs": jobs, "total_count": len(jobs)}
        def command(*args):
            return (HEAD + " " + OLD + "\n").encode() if "rev-list" in args else b"CHANGELOG.md\0package.json\0"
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
        skipped = [{**j, "conclusion": "skipped"} if j["name"] == "smoke (windows-latest)" else j for j in jobs]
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

    def test_valid_run_reuses_only_executed_jobs(self):
        jobs = [{"name": name, "head_sha": OLD, "status": "completed", "conclusion": "success"} for name in reuse.JOBS["smoke"] + reuse.JOBS["evals"]]
        jobs.append({"name": "release", "head_sha": OLD, "status": "completed", "conclusion": "skipped"})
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
