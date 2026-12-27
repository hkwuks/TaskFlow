#!/usr/bin/env python3
"""Conservatively reuse successful CI jobs for verified inputs."""
import io
import json
import os
import re
import subprocess
import sys
import time
import zipfile

SHA = re.compile(r"^[0-9a-f]{40}$")
DOC = re.compile(r"^TaskFlowDocs/(?:achieved/)?\d{4}-\d{2}-\d{2}-[^/]+/(?:[^/]+/)*[^/]+\.md$")
DEADLINE = time.monotonic() + 25
JOBS = {
    "smoke": ("smoke (ubuntu-latest)", "smoke (macos-latest)", "smoke-windows-core", "smoke-windows-fixtures-a", "smoke-windows-fixtures-b", "smoke-windows-remote"),
    "release": ("release",),
    "evals": ("evals",),
}

MERGE_TEST_STEPS = {
    "smoke (ubuntu-latest)": "Run bash smoke tests",
    "smoke (macos-latest)": "Run bash smoke tests",
    "smoke-windows-core": "Run Windows core tests",
    "smoke-windows-fixtures-a": "Run Windows fixture tests A",
    "smoke-windows-fixtures-b": "Run Windows fixture tests B",
    "smoke-windows-remote": "Run Windows remote Todo tests",
    "release": "Check release version consistency",
    "evals": "Run evals",
}


def run(*args):
    remaining = DEADLINE - time.monotonic()
    if remaining <= 0:
        raise subprocess.TimeoutExpired(args, 25)
    return subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=min(15, remaining)).stdout


def api(path):
    return json.loads(run("gh", "api", path))


def context():
    result = {key: os.environ.get("TF_CI_" + key.upper(), "") for key in ("repo", "pr", "base", "head", "run")}
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", result["repo"]):
        raise ValueError("invalid repository")
    if not all(result[k].isdigit() and int(result[k]) > 0 for k in ("pr", "run")):
        raise ValueError("invalid run or PR")
    if not SHA.fullmatch(result["base"]) or not SHA.fullmatch(result["head"]):
        raise ValueError("invalid commit")
    return result


def trusted_main_baseline(candidate, expected_head):
    """Accept only a completed successful push on main for the exact base."""
    return (isinstance(candidate, dict) and bool(SHA.fullmatch(expected_head))
            and candidate.get("event") == "push"
            and candidate.get("head_branch") == "main"
            and candidate.get("head_sha") == expected_head
            and candidate.get("status") == "completed"
            and candidate.get("conclusion") == "success")


RELEASE_PATHS = frozenset((
    ".claude-plugin/marketplace.json", ".claude-plugin/plugin.json",
    ".codebuddy-plugin/marketplace.json", ".codebuddy-plugin/plugin.json",
    ".codex-plugin/plugin.json", ".gemini-plugin/gemini-extension.json", "package.json", ".copilot-plugin/plugin.json", "CHANGELOG.md",
    "README.md", "README.zh-CN.md",
))


def reusable_release_push(repo, before, head):
    """Reuse unaffected jobs only for a single metadata-only commit."""
    empty = {key: False for key in JOBS}
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        return empty, ""
    if not SHA.fullmatch(before) or not SHA.fullmatch(head) or before == "0" * 40:
        return empty, ""
    try:
        parents = run("git", "rev-list", "--parents", "-n", "1", head).decode().split()
        if parents != [head, before]:
            return empty, ""
        raw = run("git", "diff", "--no-renames", "--name-only", "-z", before, head)
        if not raw.endswith(b"\0"):
            return empty, ""
        paths = [p.decode("utf-8") for p in raw[:-1].split(b"\0")]
        if not paths or not all(p in RELEASE_PATHS for p in paths):
            return empty, ""
        runs = api(f"repos/{repo}/actions/workflows/hooks.yml/runs?event=push&branch=main&head_sha={before}&status=success&per_page=20").get("workflow_runs", [])
        for candidate in runs:
            if not trusted_main_baseline(candidate, before):
                continue
            data = api(f"repos/{repo}/actions/runs/{candidate['id']}/jobs?per_page=100&filter=latest")
            jobs = data.get("jobs", [])
            if data.get("total_count") != len(jobs):
                continue
            passed = successful_jobs(jobs, before)
            result = {"smoke": all(n in passed for n in JOBS["smoke"]),
                      "release": False,
                      "evals": all(n in passed for n in JOBS["evals"])}
            if any(result.values()):
                return result, candidate.get("html_url", "")
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, json.JSONDecodeError):
        pass
    return empty, ""

def metadata_matches(meta, candidate, current):
    return (isinstance(meta, dict) and meta.get("repo") == current["repo"]
            and meta.get("pr") == current["pr"] and meta.get("base") == current["base"]
            and meta.get("head") == candidate.get("head_sha")
            and meta.get("run") == str(candidate.get("id"))
            and isinstance(meta.get("head"), str) and bool(SHA.fullmatch(meta["head"]))
            and candidate.get("event") == "pull_request" and candidate.get("status") == "completed" and candidate.get("conclusion") == "success"
            and (candidate.get("head_repository") or {}).get("full_name") == current["repo"])


def docs_only(raw):
    paths = raw.split(b"\0")
    if not paths or paths[-1] != b"":
        return False
    paths = paths[:-1]
    try:
        return bool(paths) and all(DOC.fullmatch(p.decode("utf-8")) for p in paths)
    except UnicodeDecodeError:
        return False


def archived_entries_only(before, after, deleted, added):
    old_sections = re.split(rb"(?m)(?=^## )", before)
    new_sections = re.split(rb"(?m)(?=^## )", after)
    if len(old_sections) != len(new_sections):
        return False

    changed = False
    for old, new in zip(old_sections, new_sections):
        if old == new:
            continue
        changed = True
        fields = re.findall(rb"(?m)^- (ID|Status|Goal|Task): (.+)$", old)
        values = dict(fields)
        if len(fields) != 4 or set(values) != {b"ID", b"Status", b"Goal", b"Task"}:
            return False
        todo_id = values[b"ID"]
        task_match = re.fullmatch(
            rb"`(TaskFlowDocs/\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]*)/`", values[b"Task"]
        )
        if (not old.startswith(b"## ") or values[b"Status"] not in (b"in_progress", b"promoted") or not task_match
                or not re.fullmatch(rb"TF?-\d{8}-[0-9a-f]+", todo_id)):
            return False
        id_line = b"\n- ID: " + todo_id + b"\n"
        if before.count(id_line) != 1 or after.count(id_line) != 1:
            return False

        active = task_match[1]
        archive = active.replace(b"TaskFlowDocs/", b"TaskFlowDocs/achieved/", 1)
        if any(active + doc not in deleted or archive + doc not in added for doc in (b"/prd.md", b"/plan.md")):
            return False
        expected = b"\n".join((
            old.splitlines()[0], b"", b"- ID: " + todo_id, b"- Status: done",
            b"- Goal: " + values[b"Goal"], b"- Task: \x60" + archive + b"/\x60",
            "- Next action: None — completed and archived.".encode(),
        ))
        if new.rstrip(b"\n") != expected:
            return False
    return changed


def reusable_followup(old, head):
    if old == head:
        return True
    diff = ("git", "diff", "--no-renames", "--name-only", "-z")
    raw = run(*diff, old, head)
    todo = b"TaskFlowDocs/todo.md"
    paths = raw.split(b"\x00")
    if todo not in paths:
        return docs_only(raw)
    if not docs_only(b"\x00".join(path for path in paths if path != todo)):
        return False

    before = run("git", "show", f"{old}:TaskFlowDocs/todo.md")
    after = run("git", "show", f"{head}:TaskFlowDocs/todo.md")
    deleted = set(run(*diff, "--diff-filter=D", old, head).split(b"\x00"))
    added = set(run(*diff, "--diff-filter=A", old, head).split(b"\x00"))
    return archived_entries_only(before, after, deleted, added)


def successful_jobs(jobs, expected_head):
    names = [job.get("name") for job in jobs]
    return {job.get("name") for job in jobs if names.count(job.get("name")) == 1
            and job.get("head_sha") == expected_head and job.get("status") == "completed"
            and job.get("conclusion") == "success"}


def windows_core_paths_unchanged(raw, allow_empty=False):
    if not raw:
        return allow_empty
    if not raw.endswith(b"\0"):
        return False
    safe = {b"hooks/test-host-parity", b"hooks/test-diagnostic-log"}
    try:
        paths = raw[:-1].split(b"\0")
        return bool(paths) and all(p in safe or DOC.fullmatch(p.decode("utf-8")) for p in paths)
    except UnicodeDecodeError:
        return False


def windows_core_inputs_unchanged(old, head):
    raw = run("git", "diff", "--no-renames", "--name-only", "-z", old, head)
    return windows_core_paths_unchanged(raw)


def find_reusable_windows_core(current):
    repo = current["repo"]
    runs = api(f"repos/{repo}/actions/workflows/hooks.yml/runs?event=pull_request&status=success&per_page=20").get("workflow_runs", [])
    checked = 0
    for candidate in runs:
        if str(candidate.get("id")) == current["run"] or not SHA.fullmatch(candidate.get("head_sha", "")):
            continue
        if (candidate.get("head_repository") or {}).get("full_name") != repo:
            continue
        try:
            old = candidate["head_sha"]
            run("git", "merge-base", "--is-ancestor", old, current["head"])
            if not windows_core_inputs_unchanged(old, current["head"]):
                continue
            run("git", "diff", "--quiet", current["base"], old, "--", ".github/workflows/hooks.yml", "tools/ci-reuse.py")
            checked += 1
            if checked > 3:
                break
            artifacts = api(f"repos/{repo}/actions/runs/{candidate['id']}/artifacts?per_page=100").get("artifacts", [])
            match = next((a for a in artifacts if a.get("name") == "taskflow-ci-" + str(candidate["id"])), None)
            if not match or not metadata_matches(metadata_from_artifact(repo, match), candidate, current):
                continue
            data = api(f"repos/{repo}/actions/runs/{candidate['id']}/jobs?per_page=100&filter=latest")
            jobs = data.get("jobs", [])
            if data.get("total_count") == len(jobs) and "smoke-windows-core" in successful_jobs(jobs, old):
                return True, candidate["html_url"]
        except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, zipfile.BadZipFile, json.JSONDecodeError):
            continue
    return False, ""


def metadata_from_artifact(repo, artifact):
    if artifact.get("expired") or not 0 < artifact.get("size_in_bytes", 0) <= 16384:
        raise ValueError("unusable artifact")
    archive = run("gh", "api", "--allow-escape-sequences", f"repos/{repo}/actions/artifacts/{artifact['id']}/zip")
    if len(archive) > 16384:
        raise ValueError("oversized artifact")
    with zipfile.ZipFile(io.BytesIO(archive)) as data:
        entries = data.infolist()
        if len(entries) != 1 or entries[0].filename != "metadata.json" or entries[0].file_size > 4096:
            raise ValueError("invalid artifact contents")
        return json.loads(data.read(entries[0]))


def release_inputs_match(repo, candidate, current, artifacts, jobs):
    attempt = candidate.get("run_attempt")
    if type(attempt) is not int or attempt < 1:
        return False
    name = f"taskflow-release-ci-{candidate['id']}-{attempt}"
    matches = [artifact for artifact in artifacts if artifact.get("name") == name]
    confirmed = any(
        job.get("name") == "release" and any(
            step.get("name") == "Confirm release input artifact" and step.get("status") == "completed"
            and step.get("conclusion") == "success" for step in job.get("steps", [])
        ) for job in jobs
    )
    if len(matches) != 1 or not confirmed:
        return False
    try:
        run("git", "diff", "--quiet", current["base"], candidate["head_sha"], "--", "hooks/release-check")
        inputs = run("bash", "hooks/release-check", "--ci-inputs", ".").decode()
        return bool(inputs) and metadata_from_artifact(repo, matches[0]).get("inputs") == inputs
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, zipfile.BadZipFile):
        return False


def find_reusable(current, tested_tree=None):
    repo = current["repo"]
    runs = api(f"repos/{repo}/actions/workflows/hooks.yml/runs?event=pull_request&status=success&per_page=20").get("workflow_runs", [])
    checked = 0
    for candidate in runs:
        if str(candidate.get("id")) == current["run"] or not SHA.fullmatch(candidate.get("head_sha", "")):
            continue
        if (candidate.get("head_repository") or {}).get("full_name") != repo:
            continue
        try:
            old = candidate["head_sha"]
            if tested_tree is None:
                run("git", "merge-base", "--is-ancestor", old, current["head"])
                if not reusable_followup(old, current["head"]):
                    continue
                run("git", "diff", "--quiet", current["base"], old, "--",
                    ".github/workflows/hooks.yml", "tools/ci-reuse.py")
            elif old != current["head"]:
                continue
            else:
                # The unchanged workflow records the checkout before PR-controlled scripts run.
                run("git", "diff", "--quiet", current["base"], old, "--", ".github/workflows/hooks.yml")
            checked += 1
            if checked > 3:
                break
            artifacts = api(f"repos/{repo}/actions/runs/{candidate['id']}/artifacts?per_page=100").get("artifacts", [])
            matches = [a for a in artifacts if a.get("name") == "taskflow-ci-" + str(candidate["id"])]
            if len(matches) != 1:
                continue
            meta = metadata_from_artifact(repo, matches[0])
            if not metadata_matches(meta, candidate, current):
                continue
            if tested_tree is not None and meta.get("tree") != tested_tree:
                continue
            job_data = api(f"repos/{repo}/actions/runs/{candidate['id']}/jobs?per_page=100&filter=latest")
            jobs = job_data.get("jobs", [])
            if job_data.get("total_count") != len(jobs):
                continue
            passed = successful_jobs(jobs, old)
            if tested_tree is not None:
                for job in jobs:
                    name = job["name"]
                    if name not in passed or name not in MERGE_TEST_STEPS:
                        continue
                    steps = [step for step in job.get("steps", []) if step.get("name") == MERGE_TEST_STEPS[name]]
                    if (len(steps) != 1 or steps[0].get("status") != "completed"
                            or steps[0].get("conclusion") != "success"):
                        passed.discard(name)
            result = {key: all(name in passed for name in names) for key, names in JOBS.items()}
            result["release"] = (result["release"] and tested_tree is not None
                                 and release_inputs_match(repo, candidate, current, artifacts, jobs))
            if any(result.values()):
                return result, candidate["html_url"]
        except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, zipfile.BadZipFile, json.JSONDecodeError):
            continue
    return {key: False for key in JOBS}, ""


def reusable_merge_push(repo, before, head):
    """Reuse PR results only for a verified, unchanged two-parent merge."""
    empty = {key: False for key in JOBS}
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo)
            or not SHA.fullmatch(before) or not SHA.fullmatch(head)):
        return empty, ""
    try:
        parents = run("git", "rev-list", "--parents", "-n", "1", head).decode().split()
        if len(parents) != 3 or parents[0] != head or parents[1] != before or not SHA.fullmatch(parents[2]):
            return empty, ""
        prs = api(f"repos/{repo}/commits/{head}/pulls")
        if not isinstance(prs, list) or len(prs) != 1:
            return empty, ""
        pr = prs[0]
        if (not pr.get("merged_at") or pr.get("merge_commit_sha") != head
                or (pr.get("base") or {}).get("sha") != before
                or (pr.get("head") or {}).get("sha") != parents[2]
                or ((pr.get("head") or {}).get("repo") or {}).get("full_name") != repo
                or not str(pr.get("number", "")).isdigit()):
            return empty, ""
        run("git", "diff", "--quiet", before, head, "--", ".github/workflows/hooks.yml")
        tree = run("git", "rev-parse", f"{head}^{{tree}}").decode().strip()
        if not SHA.fullmatch(tree):
            return empty, ""
        return find_reusable({"repo": repo, "pr": str(pr["number"]), "base": before,
                              "head": parents[2], "run": "0"}, tested_tree=tree)
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, json.JSONDecodeError):
        return empty, ""


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "impact":
        try:
            tracked = run("git", "diff", "--no-renames", "--name-only", "-z", sys.argv[2], "--")
            untracked = run("git", "ls-files", "--others", "--exclude-standard", "-z")
            raw = tracked + untracked
            if raw and not raw.endswith(b"\0"):
                raise ValueError("invalid path list")
            paths = [p.decode("utf-8") for p in raw.split(b"\0") if p]
            result = run("bash", "tools/workflow-affected", *paths).decode("utf-8")
            if not re.fullmatch(r"smoke=(?:true|false)\nrelease=(?:true|false)\nevals=(?:true|false)\n", result):
                raise ValueError("invalid classification")
        except (OSError, ValueError, UnicodeError, subprocess.SubprocessError):
            result = "smoke=true\nrelease=true\nevals=true\n"
        print(result, end="")
        print("Classification is not a passing test result; Todo merge audit always runs in CI.")
        return
    if len(sys.argv) == 3 and sys.argv[1] == "windows-core-impact":
        try:
            tracked = run("git", "diff", "--no-renames", "--name-only", "-z", sys.argv[2], "--")
            untracked = run("git", "ls-files", "--others", "--exclude-standard", "-z")
            unchanged = windows_core_paths_unchanged(tracked + untracked, allow_empty=True)
        except (OSError, subprocess.SubprocessError):
            unchanged = False
        print("windows-core=unchanged" if unchanged else "windows-core=run")
        print("Unchanged requires an independently trusted passing baseline; it is not a test result.")
        return
    if len(sys.argv) == 2 and sys.argv[1] == "windows-core":
        reused, source = False, ""
        try:
            reused, source = find_reusable_windows_core(context())
        except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, zipfile.BadZipFile, json.JSONDecodeError):
            pass
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            out.write(f"reuse_windows_core={'true' if reused else 'false'}\n")
        print("Previous successful Windows core: " + source if reused else "No reusable Windows core; normal checks apply.")
        return
    result, source = {key: False for key in JOBS}, ""
    try:
        if len(sys.argv) == 2 and sys.argv[1] == "push":
            result, source = reusable_release_push(os.environ.get("TF_CI_REPO", ""),
                                                   os.environ.get("TF_CI_BEFORE", ""),
                                                   os.environ.get("TF_CI_HEAD", ""))
            if not any(result.values()):
                result, source = reusable_merge_push(os.environ.get("TF_CI_REPO", ""),
                                                     os.environ.get("TF_CI_BEFORE", ""),
                                                     os.environ.get("TF_CI_HEAD", ""))
        else:
            result, source = find_reusable(context())
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError, zipfile.BadZipFile, json.JSONDecodeError):
        pass
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        for key, value in result.items():
            out.write(f"reuse_{key}={'true' if value else 'false'}\n")
    print("Previous successful run: " + source if source and any(result.values()) else "No reusable run; normal checks apply.")
    if source and any(result.values()):
        print("Reused jobs: " + ", ".join(key for key, value in result.items() if value))


if __name__ == "__main__":
    main()
