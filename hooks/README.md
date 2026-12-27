# TaskFlow hooks

Lifecycle hooks for TaskFlow, arranged the way `obra/superpowers/hooks` is:
a flat `hooks/` directory with extensionless bash scripts, one hook JSON per
host, and a cross-platform launcher.

```text
taskflow/hooks/
├── README.md
├── hooks.json          # Claude Code wiring
├── hooks-codex.json    # Codex CLI wiring
├── hooks-codebuddy.json # CodeBuddy wiring
├── hooks-gemini.json   # Gemini Linux and macOS wiring
├── hooks-gemini-windows.json # Gemini Windows wiring
├── hooks-dsh.json      # dsh wiring
├── hooks-trae.json     # Trae IDE wiring (copied to .trae/hooks.json)
├── gemini-prompt       # translate Gemini prompt events
├── copilot-session-start # adapt Copilot session context
├── test-gemini-package # extension package and launcher fixture
├── session-start       # SessionStart entry (extensionless bash)
├── environment-context # timestamped environment snapshot and private refresh state
├── prompt-reminder     # UserPromptSubmit: in-flight task + reinforce pointers + classification question
├── session-record      # records the host session id in the selected task
├── install-git-hygiene # per-clone Git config: Todo merge driver + local-file excludes
├── merge-todo          # the driver: merges TaskFlowDocs/todo.md by entry
├── summarize-state     # derives the state summary (shared logic)
├── repository-docs-context # syncs index metadata and derives routes
├── diagnostic-event    # launches the best-effort redacted event worker
├── diagnostic-log      # enables, disables and exports diagnostic records
├── test-diagnostic-log # privacy, export and nonblocking fixture
├── ledger-lock                 # nonblocking guard for task evidence and handoff
├── branch-base               # verify selected local base against live target
├── task-workspace            # resolve a confirmed Todo or start a development workspace
├── codex-relocate-worktree   # move a Codex checkout into the project
├── codex-relocate-files.ps1  # copy and verify Windows worktree files
├── start-worktree            # reuse a released archive or create and claim the workspace
├── worktree-owner            # per-session membership, release and checked takeover
├── worktree-archive          # shared archive association and local commit retention
├── worktree-entry            # reclaim before writing; verify external branch ancestry before planning
├── project-scope              # resolve declared project roots and linked worktree bindings
├── test-worktree-ownership   # session and remote-base integration fixtures
├── test-write-entry           # resumed writers and external first planning
├── reuse-worktree             # journaled reuse and evidence restoration
├── test-task-integrity       # planning draft and task layout regression fixture
├── test-repository-assets # hosting, draft and CI regression fixture
├── test-repository-rule-checks # rule routing, approval and archive regression fixture
├── test-version-inheritance # prior scope and planned dispositions regression fixture
├── task-run                  # claim, checkpoint and resume approved research windows
├── task-run-context          # resolve Todo records and read window checkpoints
├── run-intervals.awk         # merge verified dates and compute remaining gaps
├── run-schedule              # read approved research rules and project due windows
├── run-schedule.awk          # calculate calendar-week and calendar-month windows
├── task-children             # read child status and outstanding observations
├── task-dispatch             # deliver a scheduled observation to its designated checkout
├── test-recurring-tasks      # exercise manual, parent and scheduled entry points
├── test-recurring-schedule   # exercise due work, parent versions and host closeout
├── test-ledger-lock           # concurrent handoff guard fixture
├── test-worktree-candidates # archived worktree discovery fixture
├── test-reuse-worktree        # archived worktree reuse fixture
├── test-project-scope         # project declaration and routing fixture
├── test-project-workspace     # scoped continuation, checkpoints, archive and handoff fixture
├── test-codex-relocate.ps1   # Windows copy verification fixture
├── test-codex-relocate-integration.ps1 # Windows relocation and recovery fixture
├── test-legacy-codex-requests # preserve and report old requests
├── capability-context           # capture task, stage, session and invocation context
├── capability-valid             # validate attributed stage releases
├── capability-records           # read effective stage records and corrections
├── capability-contribution      # check contribution and artifact before approval
├── capability-evidence # records observable capability invocations
├── test-research-planning # research and decision planning regression fixture
├── external-evidence   # records outside URLs from tool events
├── capability-gate     # refuses a stage document's first body write
├── test-base-document-permit # scoped permit regression
├── test-release-write-gate # scoped release confirmation regression
├── base-document-permit # user-issued one-edit document permit
├── base-write-gate     # refuses observable edits in a TaskFlow base checkout
├── base-status-reminder # asynchronously reports uncommitted base checkout changes
├── json-field          # shared one-level JSON reader for the two hooks above
├── task-id             # the one rule for what is a legal task name; used by task/archive/reopen
├── approval-check      # the one rule for whether a Plan's current version is approved
├── completion-gate     # the one rule for what counts as an approved, finished Plan
├── repository-rule-checks # checks declared targets and evidence before approval and completion
├── version-inheritance # checks prior scope and planned dispositions before approval
├── markdown-field      # read task metadata outside fenced examples
├── research-evidence   # check evidence references for marked research tasks
├── version-baseline             # verify each task version has a Git rollback point
├── task                # explicit intake/promote/unpromote/state/progress/unaided/recover/complete edits
├── research-planning # checks research and decision planning before approval
├── research-delivery # checks approved research deliverables and completion evidence
├── archive             # full archive transaction (incl. Todo update)
├── version             # atomic version transition (changed docs only)
├── reopen              # retrieve an achieved task
├── release-version     # update release metadata and versioned install examples
├── release-readme-examples.awk # match fixed-version installation commands
├── release-check       # version literals + marketplace pin agree
├── repository-check    # read-only governance and fork readiness check; names merged clean worktrees
├── remote-topology     # per-remote fork topology + push permission (networked, opt-in, never wired to an event)
├── repo-rules          # repository preflight and default rules, including PR, Issue and CI assets
├── repository-assets  # hosting discovery, draft checks and explicit asset installation
├── templates           # the default rule documents repo-rules installs
├── todo-check          # no merge in a commit or rev range dropped a Todo entry
├── run-hook.cmd        # cross-platform launcher (polyglot batch/bash)
├── test-capability-attribution  # task and stage attribution regression
├── test-capability-context      # invocation context regression
├── test-research-evidence       # evidence structure and approval regression
├── test-capability-contribution # approval and scoped stage correction fixture
├── test-host-parity    # synthetic host event and capability declaration fixture
├── test-agent-replay   # seven-host gate and diagnostic replay fixture
├── test-environment-context # environment snapshot and refresh fixture
├── smoke-test-windows.ps1 # Windows PowerShell/cmd lifecycle regression
├── test-multi-todo              # shared task and per-item lifecycle regression
├── test-version-baseline        # real Git lifecycle regression fixture
├── remote-todo                      # explicit remote Issue Todo commands
├── remote-todo-local-list           # list and deduplicate retained local Todos
├── remote-todo-migrate              # migrate one local Todo to an Issue
├── remote-todo-promote              # promote an Issue into a TaskFlow task
├── remote-todo-reattach             # reconnect a detached task after checking phases
├── remote-todo-reattach-todo        # reconnect an unpromoted local Issue copy
├── remote-todo-to-local             # copy an Issue locally and optionally detach
├── test-json-field-arrays           # JSON string array membership regression
├── test-json-field-numbers          # JSON number parsing regression
├── test-remote-todo                 # remote Todo  regression
├── test-remote-todo-archive         # remote Todo archive regression
├── test-remote-todo-concurrency     # remote Todo concurrency regression
├── test-remote-todo-configure       # remote Todo configure regression
├── test-remote-todo-create          # remote Todo create regression
├── test-remote-todo-detach          # remote Todo detach regression
├── test-remote-todo-detach-archived # remote Todo detach archived regression
├── test-remote-todo-detach-task     # remote Todo detach task regression
├── test-remote-todo-edit            # remote Todo edit regression
├── test-remote-todo-intake          # remote Todo intake regression
├── test-remote-todo-label           # remote Todo label regression
├── test-remote-todo-link            # remote Todo link regression
├── test-remote-todo-list            # remote Todo list regression
├── test-remote-todo-migrate         # remote Todo migrate regression
├── test-remote-todo-migrate-dedup   # remote Todo migrate dedup regression
├── test-remote-todo-migrate-stage   # remote Todo migrate stage regression
├── test-remote-todo-mixed-list      # remote Todo mixed list regression
├── test-remote-todo-private         # remote Todo private regression
├── test-remote-todo-promote         # remote Todo promote regression
├── test-remote-todo-recover         # remote Todo recover regression
├── test-remote-todo-reminders       # remote Todo reminders regression
├── test-remote-todo-snapshot        # remote Todo snapshot regression
├── test-remote-todo-stage           # remote Todo stage regression
├── test-remote-todo-task-state      # remote Todo task state regression
├── test-remote-todo-to-local        # remote Todo to local regression
└── smoke-test          # assert-style smoke tests
```

The tree is the inventory of this directory, and `hooks/smoke-test` asserts
that it stays one: every file listed here exists, and every file that exists is
listed here. Adding a hook without adding its line is a suite failure, not a
review miss. What the tree does not carry is a description of behaviour — a line
can name a script and still describe it wrongly — so read the script for what it
does, and treat the line as the pointer.

## Why this shape

- **Extensionless bash** so Claude Code's Windows auto-detection (prepends
  `bash` to any command containing `.sh`) never interferes.
- **`run-hook.cmd`** is a polyglot file: on Windows, `cmd.exe` runs the batch
  half and finds Git Bash from the active Git for Windows installation without
  falling through to WSL Bash; on Unix the `:` no-op makes it a bash no-op. One
  `command` value works on every OS for Claude Code. Windows requires Git for
  Windows Bash; the launcher fails visibly when it is unavailable.
- **No language runtime.** Every hook is POSIX shell using only `awk` and
  `sed`, at the bash 3.2 + BSD userland level that stock macOS ships. There is
  no interpreter to locate, validate, or fall back from: an interpreter that is
  missing, shimmed, or a different major version is a failure mode the plugin
  does not have. Hooks are written to the POSIX subset deliberately — no
  `declare -A`, no `mapfile`, no GNU-only `sed -i`.
- **One JSON per host** (`hooks.json` for Claude Code, `hooks-codex.json` for
  Codex CLI, `hooks-codebuddy.json` for CodeBuddy, `hooks-dsh.json` for dsh,
  `hooks-trae.json` for Trae IDE); Codex's `commandWindows` lets the codex file
  point at the same launcher on Windows. CodeBuddy substitutes
  `${CODEBUDDY_PLUGIN_ROOT}` and `${CLAUDE_PLUGIN_ROOT}` alike, so its file calls
  `bash` on `session-start` directly and skips the launcher. dsh runs the hook
  through its own Claude Code bridge and does *not* put `${CLAUDE_PLUGIN_ROOT}` in
  the environment, so its file sets the variable on the command line — see the dsh
  note under Install. Trae has no plugin root at all: its file reaches the
  repository through `CLAUDE_PROJECT_DIR`, which Trae injects — see the Trae note
  under Install.

## Install

Install TaskFlow as a plugin from the repository marketplace — no file copying:

```bash
# Claude Code
claude plugin marketplace add hkwuks/TaskFlow     # or a local path
claude plugin install taskflow@taskflow

# Codex CLI
codex plugin marketplace add hkwuks/TaskFlow      # or a local path
codex plugin add taskflow@taskflow

# CodeBuddy Code CLI (not the CodeBuddy IDE client)
codebuddy plugin marketplace add hkwuks/TaskFlow  # or a local path
codebuddy plugin install taskflow@taskflow

# dsh (pack a checkout at the desired release tag)
package="$(npm pack --ignore-scripts <taskflow-checkout>)"
dsh plugin --profile web add "./$package"
```

Each host uses its own plugin or hook configuration for SessionStart:
- Claude Code auto-loads `hooks/hooks.json` (standard hooks file at the plugin
  root) and runs `run-hook.cmd session-start`.
- Codex loads the manifest's `hooks` → `hooks/hooks-codex.json`, which points
  at `session-start` and `prompt-reminder` via `${PLUGIN_ROOT}`, and at
  `capability-gate` on `PreToolUse` matching `apply_patch`. The gate reads the
  patch text, because Codex's edit tool carries no file path; see
  `skills/taskflow/references/runtime.md`, **Codex specifics**.
- CodeBuddy loads the manifest's `hooks` → `hooks/hooks-codebuddy.json`, which
  runs `bash "${CODEBUDDY_PLUGIN_ROOT}/hooks/session-start"`. CodeBuddy's own
  bundled plugins use the `CODEBUDDY_` spelling, and it substitutes the
  `CLAUDE_` spelling too, so either resolves.
- Copilot reads [its hook configuration](../.copilot-plugin/com.github.copilot/hooks/hooks.json)
  inside the [plugin package](../.copilot-plugin/). Commands use its packaged
  copies of the shared scripts via `${PLUGIN_ROOT}`.
- dsh declares `dsh.bundle` in `package.json`. The package's `dsh/index.js`
  mounts `hooks/hooks-dsh.json` on dsh's Claude Code hook bridge at load time,
  and the command sets `CLAUDE_PLUGIN_ROOT` itself: the bridge substitutes that
  variable inside the command string but never exports it, and `session-start`
  chooses its output shape from the environment. Without the prefix the hook
  emits a top-level `additionalContext`, which the bridge's codec discards.

For a non-plugin (manual) install — e.g. running hooks from a checked-out copy
outside a plugin — the old wiring still works:

```jsonc
// .claude/settings.json  →  "hooks" key
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "\"<skill>/hooks/run-hook.cmd\" session-start",
            "shell": "bash"
          }
        ]
      }
    ]
  }
}
```

Codex CLI manual install — copy `hooks-codex.json` to `<repo>/.codex/hooks.json`
(or its `[hooks]` into `.codex/config.toml`) and set the absolute script path.

CodeBuddy manual install — put the same shape in `.codebuddy/settings.json`
(project) or `~/.codebuddy/settings.json` (user) and replace the plugin-root
variable with an absolute path. The shared matcher accepts the four sources in
the current CodeBuddy documentation; earlier package inspection observed only
`startup`. The other sources have not been verified here in a live session.

dsh manual install — there is none to speak of: mounting the hook means mounting
a plugin. Add the repository as a bundle and let `dsh/index.js` do it.

Trae IDE manual install uses project-scoped `.trae/` files. Trae CLI also has a
plugin marketplace, but TaskFlow's installation there has not been verified.
From a checked-out copy:

```bash
# 1. the skill (Trae reads $PROJECT_FOLDER/.trae/skills/<name>/SKILL.md)
mkdir -p .trae/skills
cp -r <skill>/skills/taskflow .trae/skills/taskflow

# 2. the hooks: hooks-trae.json is Trae's own hooks.json format, so it is the
#    file Trae reads. <TASKFLOW_ROOT> stands in for the checkout's absolute path
sed 's#<TASKFLOW_ROOT>#<skill>#g' <skill>/hooks/hooks-trae.json > .trae/hooks.json
```

Replace `<skill>` with the absolute path of the checkout. The copy is a snapshot:
re-run step 1 after updating TaskFlow, and step 2 whenever the wiring changes.
`hooks-trae.json` wires SessionStart plus the same pre-write gate pair Claude Code
uses. Two spellings in it are load-bearing:

- **`CLAUDE_PLUGIN_ROOT='<path>'` on the SessionStart command.** Trae injects
  `CLAUDE_PROJECT_DIR` and `TRAE_PROJECT_DIR`, and no plugin root — it has none to
  inject. That variable alone decides `session-start`'s output shape, so the file
  sets it on the command line, exactly as `hooks-dsh.json` does. Drop it and the
  hook emits a top-level `additionalContext` that Trae discards, with nothing
  visible on either side.
- **`bash '<path>'` rather than the bare launcher path.** Trae uses the system
  shell: Bash on macOS/Linux, PowerShell on Windows, which has no `bash`. The
  Windows user rewrites the four commands as
  `& '<path>\hooks\run-hook.cmd' <script>`, and turns the SessionStart prefix into
  `$env:CLAUDE_PLUGIN_ROOT='<path>';` in front of it. `run-hook.cmd` finds Git
  Bash there and exits nonzero with a message when it cannot; this is the same
  Git-for-Windows requirement the Claude Code install already has.

**None of this has run on a live Trae host.** Every Trae statement here is from
`docs.trae.ai` as read on 2026-11-21; the `.trae/` paths, the injected variables,
and the `PreToolUse`/`PostToolUse` field names are documented, not measured, and a
hook that never fires or an evidence line that never records is silent in both the
gate and the recorder. Check those two first when testing on Trae.

The alternative is Trae's own switch: **Settings → Hooks → Import Hook
configuration in CLAUDE** makes Trae read `.claude/settings.json`,
`.claude/settings.local.json`, and `~/.claude/settings.json` alongside any
`.trae/hooks.json`, merging them. It is opt-in, and it routes the hooks through
Claude Code's config shape rather than Trae's, so the `.trae/hooks.json` path
above is the one this repository documents.

## Scope / safety

- `environment-context` emits an environment snapshot at SessionStart and on the
  first prompt after a local-date or session-directory change. Its timestamp is
  not a live clock. When available, the host's private plugin data directory
  stores one date and directory per host/session; otherwise a Git worktree's
  private Git metadata is used. Entries are not automatically removed. A missing
  ID or unavailable storage gives startup-only snapshots; Git-local state cannot
  reliably detect an A→B→A switch across projects. Hook output does not establish
  that the host delivered it or that the model used it. For host event and trust
  limitations see `skills/taskflow/references/runtime.md`.
- `session-start` synchronizes only deterministic routing metadata in
  `TaskFlowDocs/repository-docs/index.md` and, through `session-record`, writes
  one entry in the selected task's `sessions.md` session index, then injects
  derived routes/state. Both writes are append/update-only: `session-record`
  owns the session id, availability, timestamps, directories, and Task
  version/phase, while `Last completed`, `Next step`, and `Notes` stay
  Agent-owned. It never edits source policies, any other core task document,
  `TaskFlowDocs/achieved/`, or approval state.
  `task`, `archive`, `version`, and `reopen` are run **explicitly** by the
  Agent at the lifecycle point. `version` copies changed documents, retains
  their roots, and resets the Plan approval block for the new review cycle;
  it never grants approval.
- `prompt-reminder` is the per-prompt hook, wired on every host this repository ships
  wiring for. It runs on `UserPromptSubmit` — before the Agent decides what an incoming
  prompt means — and emits `hookSpecificOutput.additionalContext` when exactly one
  active task in the event's working tree is `planning`, `in_progress` or `checking`. One script
  serves all five: Claude Code, CodeBuddy, Trae and Codex CLI call the event by that
  name, and dsh's bridge runs the command configured under `UserPromptSubmit` and
  decodes the same envelope, so no host gets a second implementation. The state line it repeats comes from
  `summarize-state`, not from a second reader of `plan.md`. It writes nothing, has no
  per-session marker, and exits 0 on every path: a hook that timed out is discarded by
  the host while the prompt still reaches Claude, so a slow disk degrades to no
  reminder rather than to a blocked prompt. Planning gets a short capability reminder;
  a Git checkout with no TaskFlow history gets a short intake reminder. It covers
  the transition from advice to writing files or delegating implementation. Recorded
  checkouts with no active task also get the backend and capability guidance.
  Multiple tasks in a base checkout get workspace-selection guidance. A single
  `ready` task, ambiguous tasks in a linked worktree, and unusable input produce no reminder. Outside Git, a valid working directory gets the conditional target-project reminder so a task is registered where its deliverables belong. When the Plan's `## Reference Pointers` marks material with
  `- [Reinforce] \`path\` — reason`, it adds one line naming those paths between the state
  line and the classification question; a path that no longer resolves prints as
  `MISSING:` rather than vanishing. That section is the only thing it reads out of the
  Plan — the state line still comes from `summarize-state` — and a Plan that marks
  nothing produces the same three lines it always did.
  `skills/taskflow/references/artifacts.md` states who marks an entry and what earns it.
- `capability-context`, `capability-evidence`, and `capability-gate` bind the selected capability to the task, version, stage and session. PreToolUse snapshots the selection and PostToolUse records its matching successful call. Approval also checks the capability's contribution and current artifact. `task correct-stage` retires an incorrect draft choice and retains its ledger history. See `skills/taskflow/references/runtime.md` for commands and host limitations.
- The gate needs a supported input shape from a host, not merely a
  deny-capable event: the written file's path under `tool_input.file_path` with a
  tool name the scripts already match, or patch text under
  `tool_input.command` or `tool_input.input` with `tool_name: "apply_patch"`.
  Codex uses `command`. dsh uses `write`/`edit` with `file_path` and `apply_patch` with
  `input`; its current wiring is covered by synthetic events, not a real session.
  What does not depend on a gate is `hooks/task unaided`: it
  writes its own `released` line, so a stage can be declared on any host. That is
  also a carrier for unaided `Test`; a matching observed Test call is released through `capability-context release-test`. Approval reconciles each stage against its own release or declaration.
- `task declared <stage> --capability <name>` records an actual use that the
  host could not observe in a separate per-worktree ledger. The Plan marks it
  `Declared` and approval reports it separately from observed calls.
- Rules and host event maps live in `../skills/taskflow/references/runtime.md`.
- `install-git-hygiene` writes only repository-local, untracked Git state:
  `merge.taskflow-todo.driver` in the repository's own config, a
  `TaskFlowDocs/todo.md merge=taskflow-todo` line in `.git/info/attributes`, and
  two ignore rules in `.git/info/exclude` — `TaskFlowDocs/repository-docs/
  personal.md` and `TaskFlowDocs/**/sessions.md`. It never edits a tracked file
  or global config, is idempotent and silent, and is best-effort — a failure
  leaves the session unaffected. The driver is what makes two task branches
  merge `todo.md` by entry instead of by line; see
  `../skills/taskflow/references/runtime.md` for the two cases it resolves and
  the web-UI limit it does not.
- **Why the excludes live in `info/exclude`.** `personal.md` is a personal rule,
  never team policy, and `sessions.md` carries a session id, a working directory
  and `Session availability: local-only`; both belong to the clone that wrote
  them. A `.gitignore` line would be a tracked file, so it would change every
  clone's view — including a clone that does want to commit them — which is why
  the plugin writes a per-clone rule instead of asking the user to edit one.
  Two consequences worth knowing. The rule hides only **untracked** paths: Git
  applies neither an exclude nor an ignore rule to a tracked one, so a copy that
  was forced in once keeps showing in `git status`, and that is the wanted
  behaviour — a rule that hid real changes to a tracked file would be worse than
  the stale file. And it is installed by SessionStart, so a host not running
  this hook leaves the repository unconfigured: run `bash hooks/install-git-hygiene`
  once, or write the two lines into `.gitignore` yourself and accept that they
  travel with the repository.
- Lifecycle: `run-hook.cmd task intake <goal> [source]`, then `task promote
  <todo-id> <task-id> <small|large> --kind <defect|capability|internal>`,
  `task state`, `task progress`, and `task complete`; `task unaided <stage>
  --considered "<concept class>"` declares a stage that ran without a capability;
  `task recover` repairs a capability store whose `released` file outruns its
  `evidence` by discarding only the releases whose record is gone.
  Append `--root <path>` when operating outside the current repository.
  `--kind` is optional at intake and required at promote: it decides whether
  `approve` also asks that the `[PRD]` line name something that investigates a
  cause, which only a task declared `defect` is asked for.
- Smoke: `bash smoke-test` (builds temporary TaskFlowDocs fixtures and, on
  Windows, runs the full lifecycle through PowerShell 5.1 + `run-hook.cmd` in
  a path containing spaces and Chinese characters).

At branch creation, `start-worktree <type>/<slug> [base]` and `reuse-worktree start` check the live target of the selected base. A behind local base must fast-forward before planning. `worktree-owner status` lists holders and explains unknown or stale records. The final release enables handoff if the recorded checkout still matches. Moving a trusted, released worktree can preserve that release when Git registers the new path and the old path is gone, with the Git directory, branch, and commit unchanged. Use `reuse-worktree park <archived-task-id> <base-branch> --root <worktree>` to keep the archived commit and idle state while detaching for authorized local branch cleanup. Automatic and explicit handoff check the same archive association. `resume` can restore a deleted original branch from its verified snapshot. See the skill for the claim and release sequence, manual takeover, and crash recovery.

Hosts without hooks run the base flow unchanged; hooks are optional.

For an explicitly authorized non-development document edit in a base checkout, the user can run `bash <plugin-root>/hooks/base-document-permit grant <document> [document...]` from that checkout. The next observable edit whose targets are all listed consumes the permit; moves and deletions remain blocked. Only `.md`, `.txt`, `.docx`, `.pptx`, `.xlsx` and `.pdf` paths are accepted. An existing parent directory is required. Use `bash <plugin-root>/hooks/base-document-permit cancel` to revoke an unused permit. A later gate or tool failure can still prevent the edit after the permit is consumed, in which case it must be granted again. The permit is stored in the base checkout Git metadata and is not a security boundary against processes with the same permissions; its use requires the user's explicit authorization, and the agent must not grant itself an exception merely because a file has a document extension.

The `base-write-gate` checks observable file-edit targets before `capability-gate` consumes evidence. It is not a filesystem sandbox: shell and other unobserved paths can still write, and release edits may be refused. See `skills/taskflow/references/runtime.md` for host coverage.

For release preparation, projects may list release file paths in `.taskflow/release-files`, one relative path per line. After the user explicitly requests a release, the agent runs `TASKFLOW_SESSION_ID=<session> bash <plugin-root>/hooks/base-document-permit release-begin` in the base checkout and runs `release-end` when finished or cancelled. This permits matching observable edits in that session for two hours without repeated confirmation. If it expires while the same user request remains active, register again without asking the user to repeat the request. Do not start it merely because the agent decides to release. The record relies on the agent faithfully carrying out the user's request; it cannot prove that request or resist processes with the same permissions. Missing session, mixed paths, moves and deletions remain denied. Existing release checks and exact-commit approval remain required. Codex does not support hook `ask`; this path does not use it.

Codex and Claude Code also check the base checkout asynchronously after shell calls. They report existing uncommitted changes outside Todo without claiming which command or person caused them. Claude Code delivers asynchronous output to the agent on a later turn rather than showing it directly to the user. This is a Git status reminder, not a before/after comparison; ignored files and changes that disappear before the check may be missed.

## Codex worktree relocation

`task-workspace relocate` moves a newly created Codex worktree into the project. See [Codex worktree relocation](../skills/taskflow/references/runtime.md#codex-worktree-relocation) for preparation, attachment and recovery.

## Optional remote Todo backend

`remote-todo` is an explicit command, not an event-bound network hook. Run it from the user repository and invoke it using the installed plugin's `hooks/remote-todo` path. `mode-set` and `connect` configure the project; `list` combines local items with configured GitHub/GitLab sources. See `skills/taskflow/references/runtime.md#remote-todo-backend` for the operations, authentication, private recovery records, and non-atomic failure semantics. The local mode remains the default.
For a user-selected group of existing Todos, see `skills/taskflow/SKILL.md` under “User-selected work across existing Todos”. `task item-state <todo-id> <inbox|clarified|in_progress|done> <next-action>` updates one unpromoted local item; remote-associated items use their remote operation.
