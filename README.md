<div align="center">

# TaskFlow

### Durable task decisions for coding Agents.

**Local Markdown. Explicit approvals. Recoverable design history.**

[![Workflow: Skill](https://img.shields.io/badge/workflow-Skill-0f766e?style=for-the-badge)](skills/taskflow/SKILL.md)
[![Storage: Local Markdown](https://img.shields.io/badge/storage-local%20Markdown-1d4ed8?style=for-the-badge)](skills/taskflow/references/artifacts.md)
[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-e11d48?style=for-the-badge)](LICENSE)

[Get started](#get-started) · [Why TaskFlow](#the-problem) · [Compare tools](#where-taskflow-fits) · [Verification](#verification-and-ci) · [中文](README.zh-CN.md)

<img src="assets/taskflow-workflow.svg" alt="TaskFlow workflow: planning, ready, in progress, checking, completed; material changes archive the old version and return to approval." width="100%" />

</div>

## Optional diagnostic log

TaskFlow diagnostics are off by default. From the affected repository, ask the TaskFlow agent to enable diagnostics, or run `bash <installed-taskflow>/hooks/diagnostic-log enable` to enable them and `bash <installed-taskflow>/hooks/diagnostic-log disable` to stop recording. Export to a new local file with `bash <installed-taskflow>/hooks/diagnostic-log export /path/to/new-file.jsonl`; the export is never uploaded. Export requires a filesystem supporting hard links. Only fixed event categories, result categories and UTC timestamps are stored; no prompts, commands, paths, code, personal data, tool output or arbitrary capability names are recorded. Recording stops when the log reaches approximately 1 MiB; asynchronous events can be lost. For a few fixed skill names, a shell command is classified as a mention without retaining the command; a mention does not prove a read succeeded. Hosts expose different events; missing records do not establish that a capability was not used or why the model chose it.


> [!IMPORTANT]
> **TaskFlow is a workflow convention, not an Agent.** It does not select tools or take decisions itself. It may coordinate with host/harness hooks (Claude Code, Codex CLI, CodeBuddy, dsh, Trae, Gemini CLI, and Copilot CLI) for bounded bookkeeping and context summaries; hooks never write core documents and never approve. It gives humans and Agents a shared, inspectable place to record what a task means and how it changed.

<br />

## The problem

When an Agent ships code, the code is visible. The decisions that made it safe are often not.

<table>
<tr>
<td width="50%" valign="top">

### Without a durable task record

```text
chat → draft → edit → new chat → overwrite
               ↑
         "Which design was approved?"
```

- Requirements and design notes live in scattered chats.
- A new session cannot recover the real state of work.
- A requirement change overwrites the original proposal.
- Git records line edits, but not necessarily the decision boundary.
- Handoffs become another round of discovery.

</td>
<td width="50%" valign="top">

### With TaskFlow

```text
task directory → approval → implementation
      │               │
      └ old/vN/ ◀─────┘  material change
```

- One directory holds requirements, design, plan, and verification.
- States make progress and blockers explicit.
- Material decisions create a recoverable Task version.
- Markdown stays reviewable by people, Agents, and Git.
- Handoffs resume from facts instead of memory.

</td>
</tr>
</table>

## The core idea

```text
TaskFlowDocs/YYYY-MM-DD-short-slug/
├── prd.md          # what / why / scope / acceptance
├── spec.md         # how / contracts / trade-offs       (large tasks only)
├── plan.md         # approval / steps / verification / rollback
├── sessions.md     # handoff and resume context         (optional)
├── reference/      # evidence and research              (optional)
└── old/vN/         # superseded logical versions         (optional)
```

TaskFlow deliberately uses plain files. A human can read them, an Agent can load them, Git can diff them, and your project does not need another service to keep its task history.

## How the pieces fit

```mermaid
flowchart TD
    Request[Development request] --> Intake[Todo intake and task selection]
    Intake --> Worktree[Task branch and worktree]
    Worktree --> Define[PRD and optional Spec]
    Define --> Plan[Plan]
    Plan --> Review[Plan Review: coverage, verification, layer ownership]
    Review -->|sound| Approval[User approval]
    Review -->|needs revision| Plan
    Approval --> Build[Implement]
    Build --> Verify[Verify and review the result]
    Verify --> Accept[User acceptance and archive]
    Skill[TaskFlow Skill: phase guidance] -.-> Define
    Skill -.-> Plan
    Skill -.-> Build
    Skill -.-> Verify
    Capabilities[Host Skills, tools, MCP servers and Agents] -. agent selects and invokes .-> Skill
    Hooks[Optional host hooks] -. reminders, evidence and guards .-> Skill
    Hooks -. stage gate where supported .-> Define
    Hooks -. stage gate where supported .-> Plan
```

TaskFlow guides the Agent to consider useful capabilities at each phase; it does not select a particular tool. Plan Review happens before approval and is separate from the review of the implemented result. Hooks assist where the host supports them, and their coverage differs by host; see [runtime.md](skills/taskflow/references/runtime.md) for the event map and limitations.

Where lifecycle hooks run, TaskFlow can provide a timestamped system and working-directory snapshot at session start and refresh it after a date or directory change. It is not a live clock; storage and host limitations are described in [runtime.md](skills/taskflow/references/runtime.md#environment-snapshots).

## Optional remote Issue Todos

A project defaults to local `TaskFlowDocs/todo.md`. To use Issues as the Todo record, configure one or more GitHub or GitLab repositories (including self-hosted instances) and select remote mode. Run these commands from the project repository in Bash; replace the example plugin path with your installed TaskFlow location:

```bash
TASKFLOW_PLUGIN_ROOT="/path/to/installed/TaskFlow"  # replace with the installed plugin path
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" connect work github github.com owner/repo
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" connect lab gitlab git.example.org group/project
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" mode-set remote
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" list
```

The host's `gh` or `glab` must already be installed and authenticated for each host; credentials are not written to the project. Remote access happens only when requested. `list` retains local items and identifies incomplete sources. In remote mode, an explicit `bash "$TASKFLOW_PLUGIN_ROOT/hooks/task" intake <goal> --local` still creates one local item.

Use `remote-todo create`, `edit`, `label`, `stage`, and `promote` to work with a selected Issue. `migrate-to-remote <todo-id> <alias>` keeps the original local entry; `migrate-to-local <alias> <number> --detach` copies content locally and disconnects an existing association without changing the Issue. `snapshot <new-file>` saves optional historical metadata: source order, Issue numbers, states and update times. Titles, bodies and labels are omitted; the metadata may still reveal activity and become stale. Source numbers refer to configuration order at export time, so retain that order separately if it may change.

To reconnect an unpromoted local copy to its original Issue, use `reattach-todo <todo-id> <alias> --remote-authoritative` after reconciling differences. The local copy remains on disk and the remote Issue becomes authoritative; this does not update the Issue.

For a detached active task, `reattach-task <task-id>` reconnects the original Issue only when its stage matches the local task and it is not linked to another task. Reconcile any differences first; earlier local copies and detach records are retained.

Migration checks a stable Todo marker across all Issues in the selected repository before creation. Do not migrate the same Todo simultaneously from multiple worktrees or machines: the check and creation are not atomic. Editing or removing the marker outside TaskFlow can defeat later checks.

A remote write can succeed even when its response is lost. Inspect the operation ID before retrying; `resolve`, `resolve-absent --checked`, and `ack-update --checked` are explicit recovery operations. GitHub and GitLab cannot generally guarantee atomic conditional Issue edits, so concurrent changes can still race. Local recovery files must be Git-excluded; run `bash "$TASKFLOW_PLUGIN_ROOT/hooks/install-git-hygiene"` if prompted. See [runtime details](skills/taskflow/references/runtime.md#remote-todo-backend).
## Repository documents

`TaskFlowDocs/repository-docs/index.md` is the authoritative routing and check record for repository rules, repository guidance, and scoped personal rules. Repository-owned documents stay authoritative at their conventional source locations.

At SessionStart, TaskFlow deterministically refreshes index metadata for recognized documents and injects phase-applicable paths/status. The Agent reads the index first, follows its routes to authoritative sources, and records incorporated conclusions in the task Plan. The hook never copies policy text, edits source rules or core task documents, approves work, or mutates Git/hosting state.

Repository documents are authoritative. For non-trivial development, if `CONTRIBUTING.md` or `CODE_STYLE.md` is missing, TaskFlow derives the smallest evidence-based draft from the repository and asks up to three dependency-ordered questions for undecidable policy, then requires explicit user approval before the document becomes binding. `ROADMAP.md` is drafted only after the user confirms product direction; other governance documents are created only when the task needs them. Personal rules live as sections of `repository-docs/personal.md` and are limited to stricter or orthogonal personal habits; they cannot replace, weaken, or conflict with repository guidance. They are local-only and stay out of Git; anything that must be shared becomes a repository-owned document. A material applicable-document change follows the same version gate as any other task-contract change.

For fork, remote, or pull-request work, TaskFlow records the configured remotes, intended target repository, base branch, local branch relationship, freshness limits, applicable host rules, and pre-PR checks. Remote names are not proof of role, and TaskFlow never silently adds or rewrites remotes, fetches, rebases, merges, pushes, opens PRs, or claims synchronization.

TaskFlow never writes a task document in the base working tree: each task runs on its own short-lived branch and its own working tree, created before the first task document rather than before the first edit. `CONTRIBUTING.md` states the branch rule; the Skill states the worktree rule.

Because local tasks and promoted remote tasks may share `TaskFlowDocs/todo.md`, TaskFlow ships a Git merge driver for it, installed per clone by `hooks/session-start`. Two branches that each added an entry, or that changed different entries, merge without a human; the same entry changed differently on both sides is still left as a real conflict. Todo IDs are derived from the goal rather than from a counter, so two branches cut from the same base cannot allocate the same ID. Merging a pull request in a hosting web UI runs server-side and does not use the driver, so that path falls back to an ordinary content conflict.

Before creating or updating a pull request, TaskFlow reads the applicable `.github/pull_request_template.md`, satisfies every required item, records the field mapping and verification in `plan.md`, and blocks PR mutation when a required item is missing or ambiguous.

Run `bash hooks/repository-check [repo-root]` for an opt-in, read-only readiness summary. It reports missing baseline governance and ambiguous branch/remote information as `needs-user-input`, and names any task artifact left uncommitted in the checkout — an uncommitted task directory follows you to whatever branch you check out next, so the next task inherits it. The task-artifact report never changes the exit code; it is not attached to automatic hooks. `bash hooks/release-check [repo-root]` is the same kind of report for a release: it compares the version literals in all four plugin manifests, the newest `CHANGELOG.md` section, and each README's `claude plugin list` sample, and checks that the marketplace entries and the tagged plugin agree. It exits `2` on a mismatch and `3` when a manifest is missing; CI runs it on every change.

Any user correction or addition to an approved task is classified before documents change: wording or approach clarifications are work revisions that update only affected records and the Plan change log; changes to an approved goal, requirement, acceptance criterion, scope, or contract create a Task version and return to approval. TaskFlow never continues implementation using an outdated plan.

## Todo intake

With several projects in one Git repository, put project declarations in `.taskflow/projects` at the Git root. List one repository-relative project directory per line. Each declared project owns its own `TaskFlowDocs`. Git worktrees and branch baselines still belong to the repository. Move any existing `.taskflow-projects` declaration to the new location before starting a task. See the [project scope and migration rules](skills/taskflow/SKILL.md#project-scope-in-a-git-repository).

TaskFlow applies automatically only to repository development requests: features, fixes, refactors, tests, and configuration/build/CI changes. A release is the exception — it runs `RELEASE.md` directly on the base checkout, with no Todo item, task directory, branch, or PRD/Plan, and its record is the `CHANGELOG.md` section and the GitHub Release body. Read-only explanation, translation, status, research, review, and diagnosis do not create Todo or task documents; a later implementation request starts the workflow then. Explicitly invoking `$taskflow` opts planning or research into the workflow. For applicable requests, record the request first in the selected Todo backend: local `TaskFlowDocs/todo.md` by default, or an explicitly configured remote Issue repository. An item moves from `inbox` to `clarified`, then is promoted into a task directory with `prd.md`, optional `spec.md`, and `plan.md`; it enters `in_progress` after approval and closes as `done` or `cancelled`.

After verification, TaskFlow moves the whole task directory to `TaskFlowDocs/achieved/<task-id>/`, updates the Todo item's task path and status to `done`, and verifies the active path is absent. If later work belongs to that achieved deliverable, it retrieves the directory to the active root, records the Todo source and reopen reason, creates a new Task version, and returns to approval before changing implementation. Achieved tasks are read-only; their `old/vN/` history is read only when the current documents or a version summary require it.

<details>
<summary><strong>Why not just rely on Git?</strong></summary>
<br />

Git is excellent at mechanical history. TaskFlow adds **semantic history**: a task version changes only when an approved goal, requirement, acceptance criterion, scope, architecture/interface/data contract, compatibility decision, risk decision, or standard changes; wording or implementation-approach clarifications are work revisions that stay on the current version. The archived version answers what the previous proposal meant, not merely which lines changed.

</details>

## The non-invasive promise

| TaskFlow adds | TaskFlow deliberately avoids |
| --- | --- |
| A shared `clarify → approve → implement → verify → archive` protocol | Being an Agent or a task manager; proxies, daemons, or API gateways |
| Project-local Markdown as task facts | Hidden state in a hosted database or proprietary UI |
| Explicit state, approval, handoff, rollback, and recovery records | Replacing your editor, Git host, test runner, or other Skills |
| A semantic version boundary for material decisions | Forcing an Agent model, programming language, framework, or toolchain |

Before writing PRD, Spec, Plan, or Test, the Agent checks the available candidates and uses one that helps form the artifact. It registers an observable choice with `hooks/capability-context stage` before calling it. An actual unobservable invocation uses `hooks/task declared`. For Unaided, `hooks/task unaided` records where the Agent checked and either that it found no candidates or why each candidate did not fit the stage. Use `hooks/task contribution <stage>` to verify the actual contribution and current artifact location before requesting approval. Correct a draft stage with `hooks/task correct-stage`, then select again or record Unaided. Test uses `hooks/capability-context release-test`. See [runtime.md](skills/taskflow/references/runtime.md) for host and shell coverage.

TaskFlow may also coordinate with host hooks for mechanical bookkeeping and resume context. Coverage differs by host: Gemini and Copilot have fixture-tested file-write gates, but their real-session coverage is unverified. When an actual capability call cannot be observed, use an explicit declaration. Hooks never create, rewrite, or delete core task documents and never approve — the gate can only deny. Hosts without hooks run the same flow unchanged. See [runtime.md](skills/taskflow/references/runtime.md) for the event map and limitations.

## The one rule that prevents lost designs

<div align="center">

```text
ordinary edit                 material decision change
─────────────                 ────────────────────────
keep current vN               archive vN → create vN+1 → return to ready → approve
```

</div>

| This is a work revision | This creates a Task version |
| --- | --- |
| Wording, approach clarification within the approved design, typo, progress, test result | Goal, requirement, acceptance criterion, scope, architecture/interface/data contract, compatibility, risk, standard |
| Update current files + one Plan change-log line | Preserve the old version under `old/vN/`, then update current files |
| Git shows the edit | Git plus TaskFlow explain the decision |

### A concrete recovery story

```diff
  TaskFlowDocs/2026-09-05-billing-export/
  ├── prd.md                       # current v2: CSV export added
  ├── spec.md                      # current v2 design
  ├── plan.md                      # v2 approval + verification
+ └── old/v1/
+     ├── version.md               # why v1 was superseded
+     └── snapshot/                # v1 PRD / Spec / Plan recovery point
```

Someone changes the export requirement midway through implementation. Instead of rewriting the only design document, TaskFlow preserves `v1`, records why `v2` exists, and requires a new approval before implementation continues.

## Lifecycle at a glance

```mermaid
stateDiagram-v2
    [*] --> planning
    planning --> ready: PRD / Spec / Plan complete
    ready --> in_progress: explicit approval
    in_progress --> checking: implementation complete
    checking --> completed: acceptance passes
    planning --> blocked
    in_progress --> blocked
    blocked --> planning: input or condition resolved
    in_progress --> ready: material change / new version
    completed --> [*]
```

| State | Meaning |
| --- | --- |
| `planning` | Requirements, evidence, or design are being clarified. |
| `ready` | The current task documents are complete and waiting for approval. |
| `in_progress` | The approved plan is being implemented. |
| `checking` | Acceptance and quality checks are running. |
| `completed` | Verification passed; archive as read-only history. |
| `blocked` | A specific blocker is recorded with the required next input. |

## Get started

TaskFlow supports Claude Code, Codex, CodeBuddy, dsh, Trae, Gemini CLI and GitHub Copilot CLI. The hosts differ in packaging and event coverage; see the installation instructions and [runtime reference](skills/taskflow/references/runtime.md).

### Gemini CLI

Check out the release tag you want, then prepare Gemini's separate extension package. The destination must not already exist; keep it if Gemini should update from that local source.
These commands apply to releases containing the `gemini/` directory; for older tags, follow the README from that tag.

```bash
git clone --branch <release-tag> https://github.com/hkwuks/TaskFlow.git taskflow-src
bash taskflow-src/gemini/build-gemini taskflow-gemini
gemini extensions install ./taskflow-gemini
```

### GitHub Copilot CLI

Register the TaskFlow marketplace and install from it; a separate Git checkout is not required:

```bash
copilot plugin marketplace add 'hkwuks/TaskFlow#<release-tag>'
copilot plugin install taskflow@taskflow
```

This is TaskFlow's own marketplace, not the built-in `awesome-copilot` directory. Listing in an official or community catalog is subject to its discovery or review process; the commands above do not imply such a listing.

CodeBuddy and WorkBuddy Enterprise document a shared `codebuddy-plugins-official` marketplace and compatible plugin manifests. TaskFlow's presence in that official marketplace and its behavior in a real WorkBuddy session have not yet been verified.

Gemini's observable `write_file` and `replace` calls use the pre-write gate; other writes require an explicit TaskFlow workspace preflight. For Copilot CLI, command prompt-hook output is not injected by the host, so follow the TaskFlow skill's intake guidance directly. Copilot cloud jobs do not have installed plugins by default. These two integrations require real-host acceptance; fixture coverage alone does not establish that the host loaded the plugin.

## Install a specific version

The release tag identifies both the TaskFlow marketplace catalog and its matching plugin version; no second tag is needed.

When switching an existing Claude Code or Codex marketplace to a specific version, remove its `taskflow` registration in the corresponding host first with `claude plugin marketplace remove taskflow` or `codex plugin marketplace remove taskflow`. Then add the pinned marketplace and install the plugin again. If an administrator manages the Claude Code source, update that setting instead.

```bash
claude plugin marketplace add 'https://github.com/hkwuks/TaskFlow.git#v1.3.12'
claude plugin install taskflow@taskflow
codex plugin marketplace add hkwuks/TaskFlow --ref v1.3.12
codex plugin add taskflow@taskflow
```

For CodeBuddy, dsh, or Trae, select the version with a Git checkout:

```bash
git clone --branch v1.3.12 https://github.com/hkwuks/TaskFlow.git taskflow-v1.3.12
codebuddy plugin marketplace add ./taskflow-v1.3.12
codebuddy plugin install taskflow@taskflow
package="$(npm pack --ignore-scripts ./taskflow-v1.3.12)"
dsh plugin --profile web add "./$package"
```

For Trae, use that checkout when copying the files described below. Keep the checkout if its path is used by your hook configuration.

### Install with Claude Code

Add the TaskFlow marketplace, then install the plugin:

```bash
claude plugin marketplace add hkwuks/TaskFlow
claude plugin install taskflow@taskflow
```

The marketplace catalog on `main` points to the latest stable release tag. Refreshing the catalog finds that released version.

> [!TIP]
> In-session, the same two steps are `/plugin marketplace add hkwuks/TaskFlow` then `/plugin install taskflow@taskflow`.

Verify it loaded:

```bash
claude plugin list
#   taskflow@taskflow    Version: 1.3.12    Status: ✔ enabled
```

To update an existing installation:

```bash
claude plugin marketplace update taskflow
claude plugin update taskflow@taskflow
claude plugin list
```

### Install with Codex CLI

Add the same marketplace, then install the plugin:

```bash
codex plugin marketplace add hkwuks/TaskFlow
codex plugin add taskflow@taskflow
```

Codex uses the same stable release entry as Claude Code. The Git tag identifies which plugin version the marketplace installs.

Review the plugin's hooks in Codex's `/hooks` before relying on them: Codex runs only hooks the user has reviewed and trusted, so an unreviewed install reports the plugin as enabled while its hooks stay inactive. TaskFlow's Codex wiring is SessionStart, the per-prompt reminder, the pre-write gate on `PreToolUse` matching `apply_patch`, and external-lookup capture on `PostToolUse`. The gate reads the target paths out of the patch text because Codex's edit tool carries no file path (documented, not yet measured on a real Codex — see the runtime reference's **Codex specifics**). Codex call identity fields have not been verified in a real session; use `hooks/task declared` for an actual unobservable invocation or `hooks/task unaided` when no capability applies.

Verify it loaded:

```bash
codex plugin list
#   taskflow@taskflow    installed, enabled
```

To update an existing installation:

```bash
codex plugin marketplace upgrade
codex plugin add taskflow@taskflow
codex plugin list
```

### Install with CodeBuddy

Add the same marketplace, then install the plugin. These are **CodeBuddy Code CLI**
commands — the CodeBuddy IDE client does not implement them:

```bash
codebuddy plugin marketplace add hkwuks/TaskFlow
codebuddy plugin install taskflow@taskflow
```

CodeBuddy reads the catalog at `.codebuddy-plugin/marketplace.json`, which carries the same fixed release pin as the other hosts. The manifest wires the SessionStart hook plus the pre-write capability gate and its recorder, through the `CODEBUDDY_PLUGIN_ROOT` variable its own bundled plugins use.

Confirm the hooks in CodeBuddy's `/hooks` panel before relying on them: the panel is the host's authoritative entry point, and hooks it has not confirmed do not take effect.

Verify it loaded:

```bash
codebuddy plugin list
#   > taskflow@taskflow
#     Version: 1.3.12
#     Scope: user
#     Status: enabled
```

To update an existing installation:

```bash
codebuddy plugin marketplace update taskflow
codebuddy plugin install taskflow@taskflow
codebuddy plugin list
```

CodeBuddy reloads hooks, skills, and agents on `/reload-plugins` without a restart.

### Install with dsh

TaskFlow's repository root is a dsh plugin package. Pack the desired checkout first so dsh installs its declared dependencies:

```bash
package="$(npm pack --ignore-scripts <repo-root>)"
dsh plugin --profile web add "./$package"
```

`npm pack --ignore-scripts` does not run package scripts. Directly adding a local checkout can leave the hook bridge unresolved because the checkout is linked instead of installed with its dependencies.
If pnpm reports that the TaskFlow agent skill is awaiting approval, review it with `pnpm approve` in the dsh profile directory before expecting that skill to be available.

The package declares `dsh.bundle.patch`, so `dsh` appends it to the profile's
`dsh.profile.bundles` itself — there is no profile YAML to write. Booting that
profile then mounts TaskFlow's skill and its SessionStart hook.

dsh wires the same `hooks/session-start` script the other hosts run, through
`hooks/hooks-dsh.json` and dsh's own Claude Code hook bridge. Two things about the
bridge shape the wiring, and both are visible in that file: taskflow's hook is
reached through dsh's interception seams rather than a plugin manifest, and the
command carries a `CLAUDE_PLUGIN_ROOT` prefix because the bridge substitutes that
variable inside the command string but does not export it — `session-start` picks
its output shape from the environment.

dsh's SessionStart sources are `startup`, `resume`, `clear`, and `compact`; there
is no `fork`, so the dsh matcher omits it.

To upgrade, pack the new release tag and add the resulting archive to the profile.

### Install with Trae

The following configures Trae IDE using project-scoped files. Trae CLI has its own
plugin marketplace, but TaskFlow's installation and hooks through that CLI have not
been verified. TaskFlow provides a Trae IDE `hooks.json` wiring file:

```bash
# from your project, with <taskflow> the TaskFlow checkout
mkdir -p .trae/skills
cp -r <taskflow>/skills/taskflow .trae/skills/taskflow
sed 's#<TASKFLOW_ROOT>#<taskflow>#g' <taskflow>/hooks/hooks-trae.json > .trae/hooks.json
```

Use an absolute path for `<taskflow>`; Trae substitutes nothing into a hook
command, so the path in `.trae/hooks.json` must already be resolved. On Windows,
rewrite the four commands for PowerShell — `bash '<path>' <script>` becomes
`& '<path>\hooks\run-hook.cmd' <script>`, and the `CLAUDE_PLUGIN_ROOT='<path>'`
prefix becomes `$env:CLAUDE_PLUGIN_ROOT='<path>';` in front of it. The launcher
locates Git for Windows Bash there (it exits nonzero and says so when it cannot).
The skill copy is a snapshot: re-run the `cp` after a TaskFlow update.

Trae writes the same `hooks/session-start` summary the other hosts get, and wires
the same pre-write capability gate through Trae's `PreToolUse`/`PostToolUse`.
`hooks/hooks-trae.json` sets `CLAUDE_PLUGIN_ROOT` on the SessionStart command
because Trae injects no plugin root, and that variable is what makes
`session-start` emit the nested context field Trae reads.

Trae also reads Claude Code hook configs if you turn on **Settings → Hooks →
Import Hook configuration in CLAUDE**, which merges `~/.claude/settings.json` and
the project `.claude/settings.json` files with any `.trae/hooks.json`. The install
above is the path this repository documents. (Labels are those of the English UI;
Trae's display language is set in **Settings → General → Language**.)

> Trae's support is documented from `docs.trae.ai` (read 2026-11-21), not measured
> on a live host; expect the first run on Trae to be the one that confirms or
> corrects it.

### Prefer a local copy?

For development or source inspection, point the marketplace at your checked-out
copy instead of GitHub. This intentionally bypasses the stable remote pin, and
the plugin and hooks then come from files you control:

```bash
# Claude Code
claude plugin marketplace add <repo-root>
claude plugin install taskflow@taskflow

# Codex CLI
codex plugin marketplace add <repo-root>
codex plugin add taskflow@taskflow

# CodeBuddy
codebuddy plugin marketplace add <repo-root>
codebuddy plugin install taskflow@taskflow

# dsh (install a package archive built from the desired checkout)
package="$(npm pack --ignore-scripts <repo-root>)"
dsh plugin --profile web add "./$package"
```

Once installed, tell your Agent:

```text
Use $taskflow to plan, execute, verify, and archive this task.
```

Then: add ideas to the selected local Todo or remote Issue repository; promote clarified items into `prd.md`, `spec.md` (when needed), and `plan.md`; review the task documents, record approval, then implement one planned step at a time using its checklist.

> [!TIP]
> A small, obvious one-file change can still be a direct change with minimal verification. TaskFlow does not create documents merely to satisfy a process.

> [!NOTE]
> Hooks are optional. The plugin installs a SessionStart hook that injects a short derived state summary (inbox items + active tasks) and the repository-document routes for the current phase, so the Agent does not re-read the whole tree. It never creates, rewrites, or deletes `prd.md`/`spec.md`/`plan.md`/`reference/index.md`, and never approves; the only files it writes are the selected task's `sessions.md` session index and the deterministic routing metadata in `TaskFlowDocs/repository-docs/index.md`. Hosts without hooks run the exact same flow.

For mechanical lifecycle edits, the Agent can explicitly run `hooks/run-hook.cmd task intake|promote|unpromote|state|progress|unaided|complete`; these write commands are not event-bound hooks.

## Verification and CI

Every check is a plain script at the repository root — no service, no test framework, no language runtime except where the tooling needs one:

| Command | What it checks |
| --- | --- |
| `bash hooks/smoke-test` | Builds temporary `TaskFlowDocs` fixtures and drives the full lifecycle through the hooks. `hooks/smoke-test-windows.ps1` is the Windows equivalent over PowerShell 5.1 and `run-hook.cmd`. |
| `bash hooks/repository-check .` | Read-only repository readiness: missing baseline governance and ambiguous branch/remote information, reported as `needs-user-input`. |
| `bash hooks/release-check .` | Every version literal a release has to move agrees, and both marketplace entries select the tagged plugin. Exits `2` on a mismatch, `3` on a missing manifest. |
| `python3 evals/runner.py` | Offline routing evals against immutable sample task trees. The runner is repository tooling, so it is the one thing here that does need Python. |

`.github/workflows/hooks.yml` runs four jobs on every push to `main` and every pull request: `smoke` on an Ubuntu / macOS / Windows matrix, `release`, `todo-merge-audit` (no merge in the pushed range dropped a Todo entry), and `evals`. The smoke job deliberately installs no language runtime — the hooks carry none, so a hook that ever grew an interpreter dependency fails there rather than in a user's session.

`CONTRIBUTING.md` names CI as the test authority: the workflow above runs the smoke suite on three hosts for every pull request and every push to `main`, so what stays local is the checks CI does not run — the Skill validator and `git diff --check`. `RELEASE.md` is the release checklist: the version literals a release must move, the two-commit ordering a release tag and its catalog pin have to follow, and the rollback rules. It runs on the base checkout rather than as a TaskFlow task.

The hooks themselves are documented in [`hooks/README.md`](hooks/README.md) — what each one may write, why they are extensionless bash with no language runtime, and the per-host wiring.

## Where TaskFlow fits

TaskFlow is not trying to replace specification-driven development, role-based multi-agent methods, or project management. It covers a specific missing layer: **durable task facts, state boundaries, and recoverable decision history inside the repository.**

| | TaskFlow | [Spec Kit](https://github.com/github/spec-kit) | [OpenSpec](https://github.com/Fission-AI/OpenSpec) | [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Issue tracker / PM tool |
| --- | --- | --- | --- | --- | --- |
| **Primary concern** | Task state and semantic history | Spec-driven workflow | Configurable spec/change workflow | Role-based Agent methodology | Ownership and coordination |
| **Core unit** | Local TaskFlowDocs directory | Specs and workflow artifacts | Specs and changes | Agents, roles, workflows | Tickets, cards, issues |
| **Design recovery** | Explicit `old/vN/` archive | Adoption/repository dependent | Project/Git practice dependent | Workflow/repository dependent | Usually activity history only |
| **Agent interaction** | Skill instructions + bounded host-hook coordination (Claude Code, Codex, CodeBuddy, dsh, Trae) | Tool/workflow conventions | Configurable workflow conventions | Role and orchestration patterns | Usually outside Agent context |
| **Infrastructure** | Markdown + filesystem + Git | Adopted repository tooling | Adopted repository tooling | Method assets + adopted tooling | Usually a hosted service |
| **Use it with TaskFlow?** | — | Generate specs, then route reviewed task facts into TaskFlow | Route reviewed specs/changes into TaskFlow | Keep role outputs as reviewed task references | Link a ticket to its task directory |

### Choose the right layer

<table>
<tr><td><strong>Choose TaskFlow</strong></td><td>You lose task context, overwrite designs, or struggle to resume work across sessions and Agents.</td></tr>
<tr><td><strong>Choose Spec Kit / OpenSpec</strong></td><td>You primarily need a broad or configurable spec-driven development workflow.</td></tr>
<tr><td><strong>Choose BMAD-METHOD</strong></td><td>You need a role-based multi-Agent delivery methodology.</td></tr>
<tr><td><strong>Choose an issue tracker</strong></td><td>You need prioritization, ownership, deadlines, and reports.</td></tr>
<tr><td><strong>Combine them</strong></td><td>Use external tools to coordinate work; use TaskFlow to preserve the decisions that make it recoverable.</td></tr>
</table>

> [!NOTE]
> This is a positioning comparison, not a benchmark or a claim of feature parity. Check each project's current documentation before adoption.

## Guardrails, not bureaucracy

| Principle | In practice |
| --- | --- |
| **One task, one source of truth** | Keep the active task facts in one task directory. |
| **Lightest useful artifact** | Omit `spec.md` for a small, self-contained task. |
| **Archive before replace** | Capture the old logical version before a material update. |
| **Approval is explicit** | `ready` never silently becomes `in_progress`. |
| **Verification is a fact** | Record what was checked and the result in `plan.md`. |
| **Tools stay optional** | Other Skills can contribute; reviewed task artifacts remain authoritative. |

## Project map

```text
skills/taskflow/                     # the workflow itself
├── SKILL.md                         # workflow entry point
├── agents/openai.yaml               # display metadata and default prompt
└── references/
    ├── artifacts.md                 # templates and output routing
    ├── runtime.md                   # hook rules and host event maps
    └── versioning-and-recovery.md   # semantic versions and safe restoration

hooks/                               # optional host/harness hooks — see hooks/README.md
├── session-start                    # SessionStart entry point
├── capability-gate                  # pre-write gate on a stage document
├── capability-evidence              # records real capability invocations
├── session-record                   # records the host session id in sessions.md
├── summarize-state                  # derives the state summary (shared logic)
├── repository-docs-context          # syncs index metadata and derives routes
├── install-git-hygiene              # per-clone Git config: Todo merge driver + local-file excludes
├── merge-todo                       # the driver: merges todo.md by entry
├── task / archive / version / reopen # explicit lifecycle commands
├── task-id                          # the one rule for a legal task name
├── release-check / todo-check       # release literals; dropped Todo entries
├── hooks{,-codex,-codebuddy,-dsh,-trae}.json   # one wiring file per host
└── run-hook.cmd                     # cross-platform launcher

evals/                               # offline routing evals (runner.py + cases/, fixtures/)
tools/fixture-compare                # byte-compares two smoke-test fixture runs
tools/workflow-affected              # which CI jobs a changed path can affect
.claude-plugin/ .codex-plugin/ .codebuddy-plugin/   # host manifests and catalogs
dsh/ + package.json                  # dsh bundle plugin: mounts the skill and the hooks
.github/workflows/hooks.yml          # CI: smoke matrix, release, todo audit, evals
```

## License

Distributed under [AGPL-3.0](LICENSE).
