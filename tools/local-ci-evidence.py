#!/usr/bin/env python3
"""Owner-attested Windows shard results; absent or mismatched evidence never skips CI."""
import hashlib
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import tempfile

SHARDS = {"core", "fixtures", "remote"}
SHA = re.compile(r"^[0-9a-f]{40}$")
DIAGNOSTIC_KEYS = ("tree", "system", "release", "version", "machine", "python", "git", "bash", "powershell")


def command(*args, **kwargs):
    return subprocess.run(args, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, **kwargs).stdout.strip()


def git(*args):
    return command("git", *args)


def clean_head():
    head = git("rev-parse", "HEAD")
    if not SHA.fullmatch(head) or git("status", "--porcelain=v1", "--untracked-files=normal"):
        raise ValueError("commit changes and use a clean checkout before publishing local evidence")
    return head


def windows_environment():
    if platform.system() != "Windows":
        raise ValueError("Windows shard evidence requires Windows")
    git_exe = shutil.which("git")
    candidates = [pathlib.Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Git/bin/bash.exe",
                  pathlib.Path(os.environ.get("ProgramFiles(x86)", "C:/Program Files (x86)")) / "Git/bin/bash.exe"]
    if git_exe:
        candidates.extend([pathlib.Path(git_exe).parent / "../bin/bash.exe", pathlib.Path(git_exe).parent / "../usr/bin/bash.exe"])
    bash = next((p for p in candidates if p.is_file()), None)
    if not bash:
        raise ValueError("Git Bash not found")
    return {
        "system": platform.system(), "release": platform.release(), "version": platform.version(),
        "machine": platform.machine(), "python": platform.python_version(),
        "git": command("git", "--version"), "bash": command(str(bash), "--version").splitlines()[0],
        "powershell": command("powershell.exe", "-NoProfile", "-Command", "$PSVersionTable.PSVersion.ToString()"),
    }


def status_context(shard, tree, environment):
    if shard not in SHARDS or not SHA.fullmatch(tree):
        raise ValueError("invalid shard or Git tree")
    data = json.dumps({"tree": tree, "environment": environment}, sort_keys=True, separators=(",", ":")).encode()
    return "taskflow-local-windows-" + shard + "-" + hashlib.sha256(data).hexdigest()[:32]


def status_allows(statuses, owner, context):
    for status in statuses:
        creator = status.get("creator") or {}
        if status.get("context") == context:
            return (creator.get("type") == "User" and str(creator.get("login", "")).lower() == owner.lower()
                    and status.get("state") == "success")
    return False


def diagnostic(tree, environment):
    values = {**environment, "tree": tree}
    return "tf1:" + ",".join(hashlib.sha256(str(values[k]).encode()).hexdigest()[:8] for k in DIAGNOSTIC_KEYS)


def explain_miss(statuses, owner, shard, tree, environment):
    prefix = "taskflow-local-windows-" + shard + "-"
    for status in statuses:
        creator = status.get("creator") or {}
        if (str(status.get("context", "")).startswith(prefix) and creator.get("type") == "User"
                and str(creator.get("login", "")).lower() == owner.lower()):
            recorded = status.get("description") or ""
            if not re.fullmatch(r"tf1:(?:[0-9a-f]{8},){8}[0-9a-f]{8}", recorded):
                return "Owner result found, but it has no comparable environment diagnostics."
            expected = diagnostic(tree, environment)[4:].split(",")
            actual = recorded[4:].split(",")
            different = [k for k, a, b in zip(DIAGNOSTIC_KEYS, actual, expected) if a != b]
            return "Owner result differs in: " + ", ".join(different) if different else "Owner result is not successful or its context differs."
    return "No owner result found for this shard."


def api(path, *args):
    return json.loads(command("gh", "api", path, *args))


def verify(shard):
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    head = os.environ.get("TASKFLOW_CI_HEAD", "")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) or not SHA.fullmatch(head):
        raise ValueError("missing repository or commit")
    info = api("repos/" + repo)
    if info["owner"]["type"] != "User":
        raise ValueError("only user-owned repositories support owner-attested results")
    tree, environment = git("rev-parse", "HEAD^{tree}"), windows_environment()
    context = status_context(shard, tree, environment)
    statuses = api(f"repos/{repo}/commits/{head}/statuses?per_page=100")
    allowed = status_allows(statuses, info["owner"]["login"], context)
    if not allowed:
        print(explain_miss(statuses, info["owner"]["login"], shard, tree, environment))
    return allowed


def publish(shard, repo, head, context, state, description="Owner-attested local Windows shard"):
    api(f"repos/{repo}/statuses/{head}", "-f", "state=" + state, "-f", "context=" + context,
        "-f", "description=" + description)


def evidence_path(shard, head):
    gitdir = pathlib.Path(git("rev-parse", "--absolute-git-dir")).resolve()
    directory = gitdir / "taskflow-local-ci"
    if directory.is_symlink() or (hasattr(directory, "is_junction") and directory.is_junction()):
        raise ValueError("local evidence directory must not be a link")
    directory.mkdir(exist_ok=True)
    path = directory / (head + "-" + shard + ".json")
    if path.is_symlink():
        raise ValueError("local evidence must not be a link")
    return path


def run_local(shard):
    if shard not in SHARDS:
        raise ValueError("invalid shard")
    head = clean_head()
    tree = git("rev-parse", "HEAD^{tree}")
    environment = windows_environment()
    status_context(shard, tree, environment)
    evidence = evidence_path(shard, head)
    if evidence.exists():
        previous = json.loads(evidence.read_text(encoding="utf-8"))
        published = previous.get("published")
        if published:
            repo = published.get("repo", "")
            context = status_context(shard, previous["tree"], previous["environment"])
            if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) or previous.get("head") != head:
                raise ValueError("invalid published evidence; cannot invalidate it safely")
            publish(shard, repo, head, context, "pending", description=diagnostic(previous["tree"], previous["environment"]))
    evidence.unlink(missing_ok=True)
    root = pathlib.Path(git("rev-parse", "--show-toplevel")).resolve()
    fixture = pathlib.Path(tempfile.mkdtemp(prefix=".t", dir=root))
    runner, scratch = fixture / "r", fixture / "s"
    runner.mkdir()
    scratch.mkdir()
    env = os.environ.copy()
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "TASKFLOW_STDIN_SELFCHECK"):
        env.pop(key, None)
    env.update({"TEMP": str(scratch), "TMP": str(scratch), "CODEX_HOME": str(fixture / "codex"),
                "TASKFLOW_CODEX_WORKTREE_ROOT": str(fixture / "codex" / "worktrees"),
                "TASKFLOW_REPO_ROOT": str(runner), "GIT_CEILING_DIRECTORIES": str(scratch)})
    try:
        subprocess.run(["git", "init", "-q", str(runner)], check=True, env=env)
        result = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                                 str(root / "hooks/smoke-test-windows.ps1"), "-Shard", shard], cwd=runner, env=env,
                                stdin=subprocess.DEVNULL)
    finally:
        if fixture.resolve().parent != root:
            raise ValueError("local fixture contains indirect paths; inspect it manually")
        for base, dirs, files in os.walk(fixture, followlinks=False):
            for name in dirs + files:
                path = pathlib.Path(base) / name
                if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
                    raise ValueError("local fixture contains indirect paths; inspect it manually")
        shutil.rmtree(fixture)
    if result.returncode or clean_head() != head or windows_environment() != environment:
        raise ValueError("test failed or checkout/environment changed; no passing evidence recorded")
    evidence.write_text(json.dumps({"head": head, "tree": tree, "environment": environment}), encoding="utf-8")
    print(f"Local {shard} passed for {head}. Push the commit, then publish this result.")


def publish_local(shard):
    head = clean_head()
    tree = git("rev-parse", "HEAD^{tree}")
    environment = windows_environment()
    recorded = json.loads(evidence_path(shard, head).read_text(encoding="utf-8"))
    if any(recorded.get(key) != value for key, value in {"head": head, "tree": tree, "environment": environment}.items()):
        raise ValueError("local result does not match the current commit, tree and environment")
    repo = json.loads(command("gh", "repo", "view", "--json", "nameWithOwner"))["nameWithOwner"]
    owner = api("repos/" + repo)["owner"]
    if owner["type"] != "User" or api("user")["login"].lower() != owner["login"].lower():
        raise ValueError("only the repository owner can publish local evidence")
    if api(f"repos/{repo}/commits/{head}")["sha"] != head:
        raise ValueError("push the exact commit before publishing local evidence")
    recorded["published"] = {"repo": repo}
    evidence_path(shard, head).write_text(json.dumps(recorded), encoding="utf-8")
    publish(shard, repo, head, status_context(shard, tree, environment), "success", description=diagnostic(tree, environment))
    print(f"Owner-attested local {shard} result published for {head}; this is not remote proof of execution.")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "publish", "verify") or sys.argv[2] not in SHARDS:
        raise ValueError("usage: local-ci-evidence.py run|publish|verify core|fixtures|remote")
    if sys.argv[1] == "run":
        run_local(sys.argv[2])
    elif sys.argv[1] == "publish":
        publish_local(sys.argv[2])
    else:
        try:
            allowed = verify(sys.argv[2])
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError, json.JSONDecodeError) as error:
            print("Local result check unavailable (" + type(error).__name__ + "); run the CI shard.")
            allowed = False
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write("reuse=" + ("true" if allowed else "false") + "\n")
        print("Matching owner-attested local result found." if allowed else "No matching local result; run the CI shard.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError, json.JSONDecodeError) as error:
        print("local-ci-evidence:", error, file=sys.stderr)
        sys.exit(1)
