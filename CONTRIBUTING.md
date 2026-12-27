# Contributing to TaskFlow

## Before you start

- Work from a short-lived feature, fix, docs, or chore branch based on the intended base branch.
- For fork work, verify the target repository and base branch; remote names alone are not evidence. `bash hooks/remote-topology .` prints that evidence — each remote's repository, whether it is a fork, whether you can push to it, and the `--head`/`--base` a pull request should use. It needs `gh` and exits 0 either way, reporting `unchecked (…)` when it cannot look.
- Read `README.md`, `TaskFlowDocs/repository-docs/index.md`, and applicable TaskFlow task documents.
- Run `bash hooks/repository-check .` for governance, fork, or pull-request work.

## Decide which rules you are changing

This repository is the plugin, and it also holds three different sets of rules. A change to "the rules" can land in any of them, and the three differ in **who is affected** — not in which directory they sit in:

| Where | Whose rules they are | Who reads them | Cost of landing it in the wrong place |
| --- | --- | --- | --- |
| `skills/taskflow/`, `hooks/` (everything except `hooks/templates/`) | The plugin's own behaviour | Every person who installs TaskFlow, in every repository | Silently changes everyone's workflow, with no one asked |
| `hooks/templates/CONTRIBUTING.md`, `hooks/templates/CODE_STYLE.md` | The default rules TaskFlow offers to other repositories | Only a repository whose owner runs `hooks/repo-rules create` | Merely a suggestion; installing it is still their decision |
| `CONTRIBUTING.md`, `CODE_STYLE.md` at this repository's root | This repository's own development conventions | Only the people contributing to TaskFlow | Nothing for plugin users changes |

Ask **who is affected**, and the answer picks the row. Ask **which directory**, and it does not: `hooks/templates/` sits beside `hooks/`, so the directory says "plugin code" for files that are not plugin code at all. They are a copy of a rule this plugin hands to a repository that has none — the plugin behaves no differently whether they say one thing or another, and `hooks/smoke-test` asserts they stay free of TaskFlow's own implementation details for exactly that reason.

The three are not interchangeable in either direction. A rule that only makes sense for developing TaskFlow — this file's own landing and worktree rules, say — is not a rule to ship, and putting it in `hooks/templates/` would hand this repository's private procedure to someone else as advice. A rule that should govern everyone's work in every repository belongs in `skills/taskflow/` or `hooks/`, where it is written once and reaches every install; writing it here instead reaches only the people who have this clone. And a change to a template is reviewed like a plugin change even though no code runs differently, because the file ships in every install and changes the text a repository would install as its own rules.

State the row in the TaskFlow Plan before implementing. It is one line, and it is the line that decides which files the Plan's scope covers.

## TaskFlow workflow

Non-trivial changes require a Todo item, `prd.md`, `spec.md` when large, and `plan.md`. Do not implement until the Plan records user approval. Record verification and follow-ups in the Plan. Archive completed tasks under `TaskFlowDocs/achieved/` only after acceptance.

**A release is the exception.** It runs `RELEASE.md` directly, on the base checkout: no Todo item, no task directory, no PRD or Plan. `RELEASE.md` carries the approval gate a Plan's `## Approval` block otherwise provides.

## Working branches

Never implement in the base working tree. One task, one short-lived branch, created before the first edit — and before the first task document, which is written in the planning phase. A release is the one exception: it takes no branch, because it tags the base commit it already verified:

```bash
bash hooks/task-workspace start <type>/<slug> <base>
cd "<printed-task-workspace-path>"
```

- Verify the selected base against its live target remote before the branch or planning documents exist. Fast-forward a behind local base before retrying. The start command tries eligible released archives first. Each writer claims and releases its own session.
- Name the branch for its TaskFlow task, using the prefixes below.
- One active task, one working tree — not only when several tasks run at once. An archived, committed, idle worktree can later be reused through the TaskFlow handoff. What needs isolating is not just the code: a task's PRD, Plan, and its `todo.md` entry are written before implementation starts, and a task that writes them in the base checkout leaves them on whatever branch happened to be checked out.
- `.worktrees/` is ignored, so the working trees themselves never show up as changes.
- Keep a task's documents and its code on the same branch so the Plan, the diff, and the verification stay together.
- `hooks/task promote` refuses to run outside a task working tree, and `hooks/task intake` warns when it has written `todo.md` in a shared one.
- A task name is one path component in the form `YYYY-MM-DD-short-slug`, and every command that takes one checks it before joining it into a path (`hooks/task-id`). `hooks/task unpromote <todo-id> <reason>` undoes a promotion made under a name you meant to change; it refuses when the directory has been worked on, because at that point undoing it is a Git decision.
- Confirm where you are before editing. `git branch --show-current` shows the branch; `bash hooks/repository-check .` reports the local branch and warns with `Base: ambiguous` when no upstream is set.
- If a local `bash hooks/smoke-test` is warranted, run it in the worktree whose files changed, not in another checkout — the suite reads the tree it is run from.
- **Keep or remove the worktree separately from branch cleanup.** After archiving and committing a task, retain an idle worktree for reuse through the TaskFlow handoff; confirm it is unoccupied and preserve ignored files and task ledgers. Before deleting a merged branch that is still checked out, use `bash hooks/reuse-worktree park <archived-task-id> <base-branch> --root <worktree>`. The command verifies containment in the current base and retains the archive commit and idle state. Then run `git branch -d <branch>` if deletion was authorized. Do not infer a merge into the intended base from `-d` alone: Git can use the branch's upstream. If ancestry is unproven or `-d` refuses, retain the branch. Worktree removal remains an explicitly authorized alternative after inspecting tracked, untracked and ignored files; never force it.


`skills/taskflow/SKILL.md` states the same rule where the phases are defined.

### Where the commit lands

Everything above is about **isolation** — keeping a task's work off whatever branch happened to be checked out. This section is the other half: where the commits go once they exist. Two questions decide that, and they are independent — neither answer implies the other.

**A task's documents land with the task, inside its pull request.** Its PRD, Spec, and Plan; the verification record written into the Plan; and the archive that moves `TaskFlowDocs/<task>/` to `achieved/` — each is a commit on the task's branch, and they land in the task's own pull request before it is merged. They are part of what the task delivers, so they are reviewed with it. Do not push them to the base branch outside that pull request, and do not give them a pull request of their own. Either one splits the record from the change it describes, and the split is what strands a branch's commits when the pull request is merged without them.

**The archive is not an exception to that, and running `task complete` before the push is the normal order.** Nothing about the transaction needs the merge: `hooks/task complete` reads the working tree, moves the directory, and rewrites the Todo entry, and none of that consults `main`. So the sequence is — finish the work, `task complete`, commit the code, the documents and the archive together, push, open the pull request. A reviewer then sees the finished record beside the change, which is the reason the rule exists.

Getting this backwards is a real failure and it looks harmless: archiving after the merge leaves the directory and Todo rewrite on no branch, so they must either be pushed to the base outside any pull request — which the paragraph above forbids — or given a second pull request, which the same paragraph forbids for the same reason. The retention guidance `hooks/task complete` prints is about the worktree; it does not change where the archive commit goes.

This holds whatever the author's push permission. Being able to push the base branch is not a reason to land a task's documents outside the task's pull request — they are not a separate change that happens to be small. A task that lands without a pull request at all, because its whole change is bookkeeping, takes its documents the same way as its change.

**The landing claim is recorded in that pull request, not in the task's documents.** What the task did and how it landed — the commit it was pushed as, the CI run that verified it — belongs in the pull request body, where it is read with the change. Nothing is written back into `prd.md` or `plan.md` after the merge, because that would be a task document pushed to the base outside its own pull request, which is what the paragraph above forbids. A fact that exists only once the merge has happened therefore has no place in the task's documents, and needs none: what can still be checked afterwards is checked, not recorded. Write such a criterion in the Plan as a check — "verify against the merge topology" — and not as a promise to write the result back.

**Push permission routes the bookkeeping that belongs to no task.** A Todo entry edited on its own; a `reopen`; release execution, as `RELEASE.md` describes; documentation maintenance with no task behind it. None of those has anything to review and none has a pull request to ride in, so each goes straight to the target branch when the author can push it, and to a pull request when they cannot. From a task worktree that means pushing the branch's commits to the base — the branch there is a work surface, not a proposal.

**Everything else keeps its pull request.** Code, hooks, the Skill, and any document whose wording is worth reviewing do not become direct pushes because the author happens to have permission. If you are unsure which side a change falls on, it is a pull request.

Whether you can push is a checkable fact, not a job title — the target branch's protection rules, and the author's role on the repository:

```bash
gh api repos/<owner>/<repo> --jq .permissions
gh api repos/<owner>/<repo>/branches/<base>/protection
```

An unprotected branch plus a role carrying `push` is the direct path. A protected branch, a read-only role, or a fork you cannot write to is a pull request. Neither answer is permanent — protection and roles are configuration — so check rather than remember, and do not infer it from who someone is.

This does not relax the rule above. A worktree isolates a task's work; this decides where that work's commits go, and the isolation rule is unchanged.

## Branches and commits

Use short-lived branches named `feature/<description>`, `fix/<description>`, `docs/<description>`, or `chore/<description>`. Keep commits focused and use `<type>: <imperative description>` (for example, `docs: clarify fork workflow`). Separate unrelated refactors and formatting changes.

## Checks

CI is the test authority. The `Hooks` workflow selects affected checks on pull
requests and retains the smoke suite on `ubuntu-latest`, `macos-latest`, and
`windows-latest`, the release check, Todo merge audit, and evals. A main push
normally runs all checks; proven unchanged results may be reused. Do not repeat
the full matrix locally when CI will run it.

After a same-repository merge, main can reuse PR checks if the unchanged
workflow recorded the exact Git tree that landed and the corresponding test
steps actually ran and passed. If the tree, workflow, or evidence does not
match, CI runs those checks again. Release consistency additionally requires
matching release Git refs captured by the successful PR release job; legacy SHA
pins that consult commit history are checked afresh. The Todo merge audit still
runs.

To see the same conservative path classification locally, run
`python tools/ci-reuse.py impact origin/main` from the repository root. It includes
tracked and untracked changes; refresh the baseline first. `false` means a check
is unaffected, not that it passed. Unknown inputs or errors select all checks;
the Todo merge audit always runs in CI.

On Windows, an owner may optionally run an affected shard locally and let CI
reuse it when the commit tree and selected Windows and tool versions match:

```powershell
python tools/local-ci-evidence.py run core       # or fixtures / remote
git push
python tools/local-ci-evidence.py publish core   # same shard, clean checkout
```

Run the test on the committed tree before pushing; publish before opening the PR
when possible. If the PR run already checked for evidence, rerun it after
publishing. Only the personal repository owner can publish, and fork PRs do not
reuse these results. This trusts the owner's account and machine; it is not proof
of execution. Missing evidence, API errors, or environment differences make CI
run the shard normally. Re-running a previously published local shard first
invalidates its remote status, so that operation requires GitHub access. Other
platforms are still checked independently.
The CI log names mismatched tree or environment fields when the owner's status
contains comparable diagnostics; these short fingerprints are diagnostic only
and never replace the full reuse check. Windows fixture logs report individual
test durations for identifying a skewed shard.

Run locally when useful for early feedback or when CI cannot cover the case.
Two checks no CI job runs, so they stay local for
every change:

```bash
python3 <skill-creator>/scripts/quick_validate.py skills/taskflow   # <skill-creator> is wherever that checkout lives
git diff --check
```

**A surface CI does not exercise is added to CI in the same change** — not left
to a local run, and not shipped unverified. The smoke matrix exists because the
hooks have to work on three hosts; a new hook, a new host, or a changed plugin
surface belongs in it before it belongs in a pull request. When adding it in that
change is not possible, say so in the TaskFlow Plan and run it locally until it
is. A preference for CI is never a reason for something to go unverified, and CI
that has fallen behind the surface it is supposed to cover is not an authority —
keep it current, and keep it running on the hosts it declares.

**A capability that a host can carry lands on every declared host, or it says why not.**
The hosts are listed in `skills/taskflow/references/runtime.md`, and the rule is
about anything the repository can make a host do — a hook, a skill, a command, a
manifest field, an install instruction — not about hooks alone. A capability
wired on one host and silently absent on another is a defect, not a staging
decision: the absent host simply does nothing, and nothing reports that it
stopped. So a capability is not finished until either its behaviour is wired on
every declared host, or `runtime.md` states for each host which of the two it is
and why. "Support what we can, and name what we cannot" is the whole rule; the
host list is what decides how much of it is possible.

Two words are not interchangeable, and conflating them is how Codex went a month
with no gate while this file recorded it as a limitation of the host:

- **not wired** — the host supports the event and the reply shape, and this
  repository has not connected it. That is work, not a constraint.
- **not supported** — the host has no such event, or no way to see what the
  capability needs. That is a fact about the host, and it must name the mechanism
  it lacks.

A host recorded as *not supported* carries the host's own documentation as
evidence, and is re-checked when wiring changes. A host recorded as *not wired*
belongs in the host's column as outstanding work — and if it stays there across
releases, this file is where that has to be visible rather than discovered by a
user whose edits were never checked.

`hooks/external-evidence` and its wiring is the worked example of this rule:
the snapshot at #110 wired it on Claude Code only, so the next task re-wired it
per host (`PostToolBatch` where a batch event exists, `PostToolUse` with no
matcher elsewhere) and recorded dsh as *not supported* with the mechanism it
lacks. Read `runtime.md`'s event map before adding a capability, and extend it
in the same change.

Release-time checks are their own list, in `RELEASE.md`, which states which of
them CI covers and which it cannot.

Record unavailable checks and their limitations in the TaskFlow Plan. Do not claim checks or synchronization that did not occur.

TaskFlow checks every declared target for repository changes that affect a host's
behavior, configuration, installation, or usage. A task outside that scope
records why the rule does not apply. A task that applies the rule records the
planned verification for each target before approval and the actual findings
before completion. Record a host limitation with its source and usable fallback.

## TaskFlow required checks

- host-coverage: claude-code, codex, codebuddy, dsh, trae, gemini, copilot

## Pull requests

Read `.github/pull_request_template.md` before creating or updating a PR. Complete every required field and record its mapping in the TaskFlow Plan. Describe the goal, scope, TaskFlow task path, verification commands and results, remote/base assumptions, and known limitations. Do not include secrets or opaque remote payloads.

**Open it as a draft, and mark it ready only once the task's documents are in it.** A task's pull request is not complete when the code is pushed: its Plan record and its archive land in that same pull request (see Where the commit lands), and the verification record can only be written after the branch is pushed and CI has run. So the order is — push the branch, read CI, write the verification record into the Plan, commit and push it, archive the task, commit and push that, then mark the pull request ready:

```bash
gh pr create --draft --base <base> --title '<title>' --body-file <file>
gh pr ready <number>
```

A draft pull request still runs CI, so the matrix is not deferred by opening one. What it defers is the merge, and that is the point: "do not merge yet" is then a state GitHub enforces and a reader sees, where a sentence in the body is only a request. The merge that arrives before the documents do is the one that leaves them behind.

### When the last push does not have to wait for CI

Both closing pushes — the verification record and the archive — trigger a full three-host matrix, and that round is nearly impossible to fail. One case is released from waiting on it, and the condition is a path set rather than a judgement:

**The last push before the merge may be merged without waiting for its CI run when every changed path is under `TaskFlowDocs/`.** Check it against the base, not against memory:

```bash
git diff --name-only <base>...HEAD
```

Two conditions, and both are required:

- **The code commit's CI is green, and the pull request body names that run.** This releases the wait on the documentation commit; it never releases the wait on the code. A branch whose last tested code commit is red has nothing to land, whatever its remaining diff says.
- **Every changed path is under `TaskFlowDocs/`** — the task directory, `achieved/` once archived, and `todo.md`.

That is the case the rule exists for: the archive transaction moves the task directory and rewrites its Todo entry, and those land as one commit. The path set is exactly what the suite has nothing to say about. `tools/workflow-affected` already classifies `TaskFlowDocs/*/*` as affecting no job, and `todo.md` is read by the suite in one place — the `## Item template` section (`hooks/smoke-test:2786,2808`) — which `hooks/archive` never edits: it rewrites entries under `## Items` and leaves the template alone. A diff under this path is therefore not a smoke input even when it touches the Todo.

What this does not do is turn CI off: a push to `main` still runs the full matrix. What it removes is the wait on the pull request, and only for a diff the matrix has nothing to say about.
