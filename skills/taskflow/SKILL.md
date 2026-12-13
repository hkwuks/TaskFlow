---
name: taskflow
description: "Manage repository development requests through TaskFlow: features, fixes, refactors, tests, configuration/build/CI changes, and explicit $taskflow planning or research. Reassess follow-ups when advice turns into writing repository artifacts or delegating implementation, even on first use. Not for releases, which run RELEASE.md directly, and not for read-only explanation, translation, status, research, review, or diagnosis unless the user explicitly invokes $taskflow."
---

# TaskFlow

Use this skill as the single entry point for the project's task framework. It defines where task facts live and how work moves through the lifecycle. TaskFlow does not select tools: during clarification, PRD, Spec, Plan, research, and review work, first check the capabilities currently available to the Agent and use any that materially help. Review and route only incorporated task facts into the current task directory.

## Applicability gate

Apply TaskFlow automatically only when the request asks to modify a repository or deliver a development artifact, including a feature, bug fix, refactor, test, or configuration/build/CI change. Do not create or update Todo/task documents for read-only explanation, translation, status queries, research, review, or diagnosis. Reassess when the next action changes, including after a short confirmation of a proposed plan. Before writing project scripts, datasets or reports to implement that plan, or asking a subagent to produce them in the repository, the primary agent verifies the request is recorded in the target project’s selected Todo backend, reuses a matching record or creates one, and selects its task and workspace. The agreed action determines applicability, including when the target has no TaskFlowDocs yet or the conversation started elsewhere. Once the target is known, record applicable work there. Read-only investigation and read-only delegation can continue without intake. An explicit user request to use `$taskflow` opts any planning or research work into this workflow.

**A release is the exception: it does not pass through TaskFlow.** `RELEASE.md` is the procedure, and it runs from the base checkout with no TaskFlow task, no Todo item, no branch, and no PRD, Spec, or Plan. Its record is the `CHANGELOG.md` section and the GitHub Release body. An explicit `$taskflow` request, or a release that changes the plugin itself rather than shipping what is already merged, is ordinary development work and is handled as one.

Decide this applicability before Todo intake. If TaskFlow does not apply, answer or investigate directly and stop reading this workflow.

**The order is TaskFlow first, then the phase, then the capability.** When the applicability gate applies, the work enters TaskFlow before any of it is done, and every capability is selected and invoked inside a phase, not before one exists. Three failures follow from getting this backwards, and all three are ordinary rather than exotic. Research done before the record exists has no phase to belong to, so the record written afterwards cannot describe where that work came from and the reader cannot tell it happened. Work carried far enough to have findings before anyone asks whether it should be recorded is work whose registration is now a formality performed after the fact. And a capability that helps is easiest to notice while the phase is being done, so a phase entered without one tends not to acquire one.

This is an order, not a second gate: an applicability decision that is wrong is still correctable, and a task entered early is cheaper to re-scope than work whose origin cannot be reconstructed. It does not make every request a task either — the applicability gate above still decides whether a task exists at all, and a request that fails it is answered directly. Where it does apply, this is what "before" means: the Todo record exists before implementation, and the capability for a phase is chosen when that phase starts, which is what makes it recordable as that phase's rather than as an unattributed call.

TaskFlow may coordinate with host/harness hooks (Claude Code, Codex CLI, CodeBuddy, dsh, and Trae) for bounded bookkeeping and context. Host hooks are optional optimization, not a prerequisite: an environment without hooks runs the same flow. See [references/runtime.md](references/runtime.md) for what hooks may and may not do.

### Proposals and confirmed follow-ups

When proposing an executable next step, keep its project, existing Todo ID (or full Issue identity), task, workspace, Plan version, action and prerequisites together in the conversation. Include the task reference in the proposal when known. An ordered sequence retains its conditions. Advice alone changes no project file and claims no workspace.

A short confirmation accepts the latest unambiguous single proposal. If the user was offered mutually exclusive options, resolve which one they chose. After compaction or a restart, recover the proposal from verifiable conversation and project records. For semantic matches compare the deliverable, acceptance and next step. Ask only when the unresolved choice changes the outcome or workspace. A unique active task or similar wording alone does not establish intent.

After confirmation in a Git project, run the installed entry point from that project. In a non-Git project keep the file-mode workflow: verify the Todo, Plan, phase and prerequisites in the intended directory before editing.

- Existing task: `bash <hooks>/task-workspace continue <todo-id> [known-worktree] [--version vN]`. A promoted remote Issue has a local reference ID. Check the Issue explicitly when its live state determines the action. Read back the current Plan, approval and results. Skip finished work, preserve conditions (such as blind review before a run), and re-scope or reopen when required. A claim does not grant Plan approval.
- New development task: from the intended project, run `bash <hooks>/repo-rules preflight --root <target-project>` before choosing a branch or drafting task documents. To start directly, run `bash <hooks>/task-workspace start <type>/<slug> [base]`. It checks the target base and attempts a locked handoff of an eligible released archive before creating a worktree. Set `TASKFLOW_WORKTREE_DIR` to the project's worktree directory name when required. Use the printed workspace for intake/promotion and all edits. If intake already ran in the base, carry the exact Todo record into the selected workspace and retry its promotion; preserve any unrelated changes.
- Codex desktop: use the direct `task-workspace start` entry from the project's base checkout when the current chat permits the selected worktree path. Follow the chat's placement rules when requesting approval for Git metadata writes. Link the verified checkout when attachments are available and use its actual path for the subsequent commands.
- User-triggered Codex fallback: use the project Action when the user needs to start the operation themselves and the host allows it. After the same repository-rule preflight, run `bash <hooks>/task-workspace action prepare <type>/<slug> [base]`. Share the prepared branch, base and directory, then have the user click the configured Action. In the original chat, run `bash <hooks>/task-workspace action status` with the same session identity, link the checkout when attachments are available, and use the verified path. Prepare older requests again. Inspect and continue any existing worktree through the normal TaskFlow entry. See [Codex project Action setup](references/runtime.md#codex-project-action-for-worktrees).
- A blocked entry stops development writes, including patches, shell edits and delegated implementation. Resolve the reason and retry. With an unborn Git base, agree the first commit's file scope with the user before creating it. An unobservable host write still requires the same agent-side workspace check.

### PR, Issue, and CI assets

The repository preflight lists GitHub or GitLab PR/MR templates, Issue templates, and CI files in the target Git root. When hosting is ambiguous, run `bash <hooks>/repo-rules assets discover --remote <target-remote> --root <project>`, or specify the known platform. For an external or nonstandard configuration, identify a repository-owned file and record what it proves. Check only the assets that the task will use.

Before opening or updating a PR/MR or Issue, read the applicable repository template and fill it with actual facts. Explain the affected behavior and reason, concrete reproduction and expected results for defects, or the use case and acceptance criteria for requests. Include commands and observed results where applicable, and explain missing evidence. Run `bash <hooks>/repo-rules assets check pr|issue --body-file <draft> --root <project>` before publishing. It reports native templates and rejects empty or placeholder-only drafts. Use `--path <repository-file>` for a documented alternative or `--defer <reason>` for an agreed deferral. Check the selected template's individual requirements yourself. For a remote Todo source in another repository, establish and read the template in that target.

Use `repo-rules assets show pr|issue` as a starting point when the repository lacks a template. Customize the draft with the project's vocabulary, rules, and verified instructions before an authorized `repo-rules assets create pr|issue --body-file <draft>`. Preserve existing templates. General template instructions can ask for future case-specific details, which the actual submission must fill in.

For work that configures or changes CI, add `## Repository Asset Checks` to the Plan with `- CI: uses | <repository-relative-file> | <job and real verification>` for an existing configuration, or `- CI: deferred | <reason and proposed local checks>` if new CI is still planned or its configuration lives outside the repository. Read the relevant config and confirm its job and trigger. When authorized to create it, `repo-rules assets create ci --check-script <tracked-script> --environment <runner-or-image>` configures a project check that already has a Bash entry point. Run the exact command in a suitable environment and verify that failures are reported. If no verified command exists, record the missing evidence and applicable local checks. A release-only job or a successful placeholder provides no evidence about testing the change.

After any verified workspace selection, tell the user the actual worktree path and current branch in the chat. When the result says `Worktree origin: reused`, explicitly say the worktree was reused. A `created` result means a new worktree, and `existing` means continuation of the current task. For an `unknown` origin, report the verified path and branch without guessing. Do not report a failed handoff as successful. Apply the same rule after a direct start, explicit start or resume handoff, and Codex Action status or retry. Do not rely on a tool's terminal output reaching the user.

## Source of truth

### Project scope in a Git repository

A Git repository can explicitly declare independent TaskFlow projects in `.taskflow/projects` at its Git root. List one repository-relative directory per line. Use blank lines for spacing and start comments with `#`.

```text
BenchMark
DataAnalysis
```

Commit the declaration and project directories to the chosen development base before creating their worktrees. A directory inherits the nearest declared project in its Git repository. Without a declaration the Git root remains the default. Independent Git repositories resolve their own project configuration. Report existing unregistered `TaskFlowDocs` locations for the owner to review.

To migrate an existing `.taskflow-projects` file, create `.taskflow/`, move the declaration to `.taskflow/projects`, and commit the move to the development base. The project paths stay relative to the Git root. If both files exist, `.taskflow/projects` is authoritative and TaskFlow reports the superseded path. Archive verification can still read a legacy declaration from its Git commit. After restoring a checkout that uses the old path, migrate its declaration before continuing work.

Use the printed `Task project` path for commands and task artifacts when it appears. Commands with `--root` can name the declared project directory explicitly. A managed worktree binds its task and stage records to one project at a time. The Git checkout, branch baseline and ownership lock still cover the whole repository. Archive and handoff retain the original project's identity. For scheduled dispatch, record the absolute project path inside the designated checkout.

### Task artifacts

For an active task, the task directory is:

```text
TaskFlowDocs/YYYY-MM-DD-short-slug/
```

`TaskFlowDocs/repository-docs/index.md` is the authoritative routing and check record for repository documents, repository rules, and personal rules. Maintain or read it first, route by phase, then load the listed source documents; those source documents remain authoritative for policy content. Record selected paths and incorporated conclusions in the active task Plan. If the task needs a rule that the repository does not provide, use the repository-document rules below before implementation.

The project Todo backend is selected in `TaskFlowDocs/remote-todos.conf`: absent configuration defaults to local `TaskFlowDocs/todo.md`; explicit remote mode uses configured GitHub or GitLab Issues as the Todo records. Record each qualifying request in the selected backend before task selection, or use the existing records when the user selects multiple Todos for joint work. A promoted remote Issue gains a minimal local task reference; the Issue remains the Todo record, while `TaskFlowDocs/<task-id>/` remains authoritative for task requirements, design, plan and verification. A user may explicitly choose local intake for one item with `hooks/task intake ... --local`.

Required artifacts:

- `prd.md` — goal, requirements, scope, and observable acceptance criteria.
- `plan.md` — current Task version, state, approval, steps, progress, verification, review, risks, rollback, and follow-ups.

Conditional artifacts:

- `spec.md` — required for a large task; optional for a small, self-contained task.
- `reference/` — optional research and evidence. Create `reference/index.md` only when the material is numerous enough to need navigation.
- `sessions.md` — session/resume index. Optional as a file; whether an entry must be written is a condition, stated under **Sessions and collaboration**.
- `old/vN/` — only for a superseded logical version.

Never create a second task fact source such as a root `SPEC.md`, `TaskFlowDocs/plan.md`, or an automatic review file for the same task. In local mode `TaskFlowDocs/todo.md` is the local Todo inbox; remote mode retains any existing local entries and uses Issues as the selected remote records. Local task references contain only the metadata needed for the task and do not replace the remote Issue.

Task documents are read by the user and parsed by hooks, so they carry two languages at once. Write the prose, and any section heading the boundary does not name, in the user's working language; keep the lines hooks match — the section and entry headings they match by name, the `## Approval` fields, `> Task version:`, `> Status:`, `- Status:` lines, Todo field names, and `- [ ]` / `- [x]` markers — in English exactly as the hooks expect. The rule binds the document, not its drafter: a capability invoked for a phase supplies a shape to fill, and prose folded in from it is written in the user's working language like any other. `references/artifacts.md` states the boundary as an explicit name list, and says why a heading outside it is free to be translated, why a scaffold arrives in English whether `hooks/task promote` or a capability's template wrote it, and why that exemption stops at the headings. Existing documents, including everything under `TaskFlowDocs/achieved/`, are not rewritten for language.

Required task-document content is a floor, not a length limit: retain relevant material from tools and add sections or examples when they help. Scale detail to complexity and risk, and review whether the document supports implementation and verification rather than counting headings or words. See `references/artifacts.md` for the machine-readable boundary and fenced-example rules.
## Triage and lifecycle

After the request passes the applicability gate, first record or update its Todo item. Then inspect the repository, `TaskFlowDocs/repository-docs/index.md`, applicable project rules, active and achieved TaskFlowDocs tasks, tests, configuration, Git state, and uncommitted changes. Separate findings into confirmed facts, user decisions, technical unknowns, and explicit exclusions. When the user selects existing Todos for joint work, those records satisfy the intake requirement; do not create a summary item.

## Remote Todo operations

Paths beginning `hooks/` in this section are relative to the installed TaskFlow plugin root, derived from this `SKILL.md` location, not from the user repository. Run them with the user repository as the working directory (or pass `--root`).

Remote mode is opt-in per project. Set a default with `bash hooks/remote-todo mode-set remote`, add sources with `bash hooks/remote-todo connect <alias> github|gitlab <host> <owner/repo-or-group/project>`, and inspect the mode with `bash hooks/remote-todo mode`. Host is a hostname, not a credential-bearing URL. A project may connect multiple sources, including self-managed hosts. `gh` or `glab` must already be installed and authenticated for the selected host; never put credentials in the project config. Run `bash hooks/install-git-hygiene` explicitly if a remote write says its local recovery store is not Git-excluded.

`bash hooks/remote-todo list` reads configured remote Issues explicitly and includes retained local entries; it never runs from an automatic hook. A source error makes the result incomplete, and a local entry is hidden only when its linked remote Issue was actually read. `snapshot <new-file>` is optional and stores only source order, validated Issue numbers, states and update times; it excludes titles, bodies and labels, but the metadata may still be sensitive or stale. Do not treat it as a current source for edits.

For remote intake, choose the target with the user, then use `create <alias> <title> <body-file>`; `-` reads the body from stdin. Use `edit <alias> <number> title|body <value>` (body value is a readable file), `label <alias> <number> add|remove <label>`, and `stage <alias> <number> <stage>` for explicit operations. Stage labels are reserved for TaskFlow. Missing TaskFlow stage labels are created as needed; repository label creation requires permission. Concurrent remote changes can still race between a read and a write. Re-read and report discrepancies; do not promise atomic conflict prevention.

`promote <alias> <number> <task-id> small|large --kind <kind>` creates a local task scaffold and minimal association, then synchronizes its stage. Linked task state, archive and reopen synchronize their stage; if the remote call fails, local transition is not started. Remote success followed by local failure is not an atomic transaction: inspect both sides. `migrate-to-remote <todo-id> <alias>` copies one local entry and retains its original; `migrate-to-local <alias> <number> [--detach]` copies remotely stored content locally without changing the remote Issue. Detaching an associated task keeps its approved task contract, saves a local reference copy and stops later remote updates. `reattach-todo <todo-id> <alias> --remote-authoritative` reconnects an unpromoted local copy to its original Issue after the user chooses the remote as authoritative; retain local content and do not write the Issue. `reattach-task <task-id>` reconnects only after checking the remote Issue is unclaimed and its stage matches the local task; reconcile differences explicitly first.

A failed or timed-out write may already have succeeded remotely. Keep its operation ID; do not blindly retry. `resolve <operation-id> <number>` verifies a creation marker, `resolve-absent <operation-id> --checked` records the user's explicit verification that no Issue was created, and `ack-update <operation-id> --checked` records the user's review of an uncertain update. Recovery records are local-only and must not contain credentials. Stale lock directories after a crash require inspection; never remove user data to clear them. See `references/runtime.md` for commands, privacy limits and platform caveats.
### Todo-first intake

When the user only asks to record a Todo, write it to the selected backend and report the result, then stop. Do not investigate the work described by the Todo, research solutions, inspect its implementation, or start planning. Existing intake-time duplicate and similarity checks may still run. This applies to local and remote backends. Keep the backend’s exact-duplicate and write-error handling. If the user also asks to start the work, continue to task selection and the overlap check below.

Every request within TaskFlow's applicability boundary enters the selected Todo backend before task selection, except when the user has selected existing Todos for joint work: use those existing records instead of creating a summary item. For a local item record its ID, source, goal, status, next action, update date, and external identifier/link when one exists. For a remote item select the configured repository and create or use its Issue; preserve its platform, host, project and Issue number. Deduplicate imported items by source plus external identifier; preserve distinct requirements even when imported as a batch. A batch may carry common source metadata, but it is never itself a task, PRD, or requirements source.

Prefer `hooks/task intake`, `promote`, `unpromote`, `state`, `progress`, `unaided`, and `complete` for their bounded mechanical edits. Use Agent edits for semantic content and cases those commands do not cover. These commands are explicit Agent actions, not automatically bound hooks. When a Todo ID is known, use `hooks/task get <todo-id>` to read that entry instead of loading the entire Todo file; retrieve every relevant entry when checking overlaps, and read the whole file when a repository-wide review or structural check needs it.

A task name is one path component, `YYYY-MM-DD-short-slug`, and every command that takes one validates it (`hooks/task-id`) before joining it into a path — `promote` runs `mkdir -p` on it, and `archive`/`reopen` move a directory named by it. `task unpromote <todo-id> <reason>` is `promote`'s inverse: it removes the directory and returns the entry to `inbox`. It requires the file list and content fingerprints recorded in the Todo at promotion, an untracked directory, a requested approval, and planning status. A changed or missing document, any additional entry, or an older promotion without fingerprints requires manual inspection. If withdrawal is interrupted after capturing the directory, inspect the sibling `.unpromote.<task>.*` recovery directory and the Todo before resuming.

Do not create, reopen, modify, or select a task before the Todo record exists. After promotion, retain lifecycle metadata, source identity, and one task link in Todo; do not duplicate task facts. Update the Todo status as the linked task moves through `inbox → clarified → promoted → in_progress → done/cancelled`.

**Report overlap before you commit to a task.** A Todo record existing is not a fact that the work is unclaimed. Once the Todo record or user-selected records are identified and before a task is created or selected, compare each against the live Todo items and the active tasks, on two axes: item against item, and request against task. `hooks/task intake` reports word-overlap candidates on standard error; that is a hint about wording, not a finding, and it is silent whenever the two goals happen to share little vocabulary. The judgement is yours, and where a candidate is real — the same work, a scope another item already covers, or two goals that cannot both hold — report the overlap. If the user has already clearly decided how it should be handled, state and follow that decision; otherwise get their choice before planning either one. When starting work, report entries covering the same work; never merge, close, or re-scope another entry on your own. Only duplicated *requirements* are quietly folded: two items recorded in one turn that trace to the same source and the same external identifier are one item.

### User-selected work across existing Todos

When the user asks to handle several existing Todos together, use those records; do not intake a new summary Todo. Select one existing item as the primary; promote it into one task, branch, and worktree, or continue its existing active task when appropriate. Use one PRD, Spec when required, and Plan. This explicit user direction takes precedence over splitting the items merely because they are independently releasable. Do not promote an already active task belonging to another owner or overwrite its documents.

In the Plan add `## Related Todos`, the exact line `- Primary Todo accepted: no`, and list the primary ID or remote source and Issue number plus every other selected item's identity, acceptance, result, and next action. Keep only the primary's ordinary `Task:` link; do not assign the shared task path to other Todo entries. Read each source before changing it. For an unpromoted local item use `hooks/task item-state <todo-id> <inbox|clarified|in_progress|done> <next-action>`; it changes only that record and keeps its prose. For a remote Issue use `hooks/remote-todo stage <alias> <number> <stage>` and its existing uncertain-write recovery. Do not use the local command for a remote-associated record. Record each actual outcome; a failure in one item does not prove another succeeded.

Mark an item done only after its own acceptance. Leave unfinished items in their own backend with a next action. Task phase changes affect only the primary; never imply they changed the others. When the primary is accepted, change the Plan line to `- Primary Todo accepted: yes`. Completion and archive require that line whenever `## Related Todos` exists; if the primary is unfinished, retain the shared task active rather than closing it. Once all work being delivered is checked and the user has accepted the primary, the ordinary completion transaction archives the shared documents and primary; other entries keep their individual status and their references in the archived Plan. Reopening that task reopens only its primary. If an unfinished item is later picked up, use its existing record and task selection rules. An uncertain remote write must be investigated using its operation ID before retrying.

### Existing-task-first selection

For an approved research task that repeats across observation windows, use the manual checkpoint workflow in [references/recurring.md](references/recurring.md). A new observation continues the existing task. When the Plan records a Research Schedule, run `task-run due` to find gaps, missed windows and newly due work. Continue other eligible windows if one is busy or awaiting evidence.

When the user asks to schedule the research, connect the host's recurring prompt to `task-dispatch` in the designated checkout. Bind the Todo, version, time zone and observation-window rule when setting up the schedule. Use the same claim and save protocol as a manual run. The recurring research reference includes a Codex prompt and return statuses.

Search active tasks before creating a task. Also compare against achieved tasks to identify a later request that belongs to an achieved deliverable. Compare the request with each task's goal, deliverable, owner, scope, acceptance criteria, open questions, and next Plan Step.

| Request relation | Required action |
| --- | --- |
| Advances an active deliverable, planned step, open question, verification, or follow-up | Maintain that task |
| Materially revises the same deliverable | Version that task and obtain re-approval |
| Belongs to an achieved task's deliverable | Retrieve that task, version it, and obtain re-approval |
| Has an independently releasable outcome **and** independent acceptance criteria | Create a related task |
| Has different owner or accountability | Create a related task |
| Mixes existing-task work with an independent deliverable | Present the split and await the user's choice before creating a second task |

A new session, new Agent, or a changed implementation detail is never by itself a new-task trigger. Before continuing an existing or retrieved task, read its current PRD, Spec when present, Plan, applicable repository documents, approval/version/status, next Step and checklist, and latest verification. Update the Plan after meaningful work, including progress, decisions, deviations, and verification; do this before starting unrelated work.

**A task's requirements are its own.** No task owns another task's documents, and this one is not an exception for a parent or a child: a child that finds its parent's approved requirement wrong reports the finding in its own `plan.md` and to the user, and does not edit the parent's `prd.md`, `spec.md`, or `plan.md`. The parent's requirements change only through its own User-change trigger, in its own working tree, by whoever owns that task — that is a separate act from the child's work, and it is not made easier by the two being in flight together.

Record the relationship and the version it rests on. `plan.md`'s `## Related Tasks` carries the direction as well as the link, and a child records there the parent Task version it planned against. When the parent moves to a new version, the child is reading a description of the system that has changed: re-record the parent version before continuing, and re-obtain approval only if the change touched the child's own approved contract. Prefer a child that depends on the parent's *outcome* over one that depends on its *internals*; the second is what forces the two to move together.

When work targets a pull request, fork, or Git remote, inspect the configured remotes, intended target repository, base branch, local branch/base relationship, and available repository-host guidance such as contribution guides, PR templates, CODEOWNERS, branch or CI rules, and host metadata. Remote names are conventions, not proof: never assume `origin` is the fork or `upstream` exists. Before creating or updating a PR, read the applicable PR template, treat unchecked fields as required unless explicitly optional, map every field to the PR title/body/checks/user decision, and record the template path, mapping, and verification in `plan.md`. A missing, ambiguous, or conflicting required item blocks PR mutation. Record URLs with credentials redacted, freshness limits of remote-tracking data, reviewed source paths, conclusions, and required pre-PR checks in the catalog or linked TaskFlow document. Do not silently add or rewrite remotes, fetch, rebase, merge, push, open a PR, claim synchronization when access fails, or copy secrets, tokens, private data, or opaque remote payloads. If target or base cannot be established from current evidence, stop and ask the user.

### Repository document environment

`TaskFlowDocs/repository-docs/index.md` is the routing/check record, not a copy of source policy. Before non-trivial work, maintain or read it first. Its deterministic SessionStart synchronizer records recognized repository-document paths with class, applicable phases, existence, and status, and one row naming the personal-rule location — marked `Exists: local`, because that file is never committed and the index is. Whether this clone has a personal rule is a per-clone fact, so the synchronizer reports it on the session route line instead of writing it into the committed index. The hook may update only this routing metadata and inject applicable paths/status; it never edits source documents, task core documents, approval, or Git/hosting state. Add an unrecognized candidate only after user confirmation.

Repository-owned documents live at their conventional repository locations, with the repository root preferred for README, contributing, code style, and roadmap documents and platform-standard directories used for PR templates, CODEOWNERS, CI, and similar files. Never copy or symbolically link them into `repository-docs/`; that directory contains `index.md` plus optional local personal rules in `personal.md`, which is never committed. Source documents are authoritative. Refresh the catalog after their addition, removal, move, or relevant change. If a changed source rule affects approved work, apply the user-change trigger before continuing.

When a non-trivial development task needs a missing repository-owned document, help the user create the smallest evidence-based document at its conventional source location. **A repository that has never carried rules is the common case, not an edge one**: the plugin ships a default `CONTRIBUTING.md` and `CODE_STYLE.md` under `hooks/templates/`, and `hooks/repo-rules show <name>` prints one without writing anything, so the user can read the actual text before deciding. `hooks/repo-rules create <name>` writes it, and refuses when the file already exists — a repository that has rules owns them, and replacing one would discard a decision somebody made. Never create either unasked: showing is not installing, and the reminder that points at these commands says so. `hooks/repo-rules check` reports places where an existing rule and this workflow would disagree — a rule requiring every change to go through a pull request, a commit prefix other than `<type>: `, a rule that commits straight to the main branch — naming the file and line each time. Those are keyword matches, so the output says *possible* conflict and never resolves one. For missing `CONTRIBUTING.md` or `CODE_STYLE.md`, derive confirmed practice from repository files, scripts, tests, CI, code patterns, history, and host guidance, ask at most three dependency-ordered questions for undecidable policy, draft the document, record evidence and intended effect in the Plan, and obtain explicit user approval before it becomes binding. Create `ROADMAP.md` only after the user confirms product direction; create README, PR templates, CODEOWNERS, CI, release, code-of-conduct, or similar documents only when the task needs them. Never create an empty template, fabricate policy, or treat a personal rule as a substitute. If legacy copies or symbolic links exist under `repository-docs/`, report them, stop using them, and index the authoritative source path; do not migrate or delete them without explicit user authorization.

Select documents by phase: code work uses code style and contributing guidance; commits/PRs use contributing, commit rules, PR templates, CODEOWNERS, and branch/CI rules; design/API/UX work uses design and architecture guidance plus relevant README behavior; release work uses release/changelog guidance; roadmap work uses roadmap and README. Record applicable documents and incorporated conclusions in the task `plan.md`. For work that changes code, tests, build or CI, resolve missing CONTRIBUTING.md and CODE_STYLE.md before Plan approval. Run the repository rule preflight against the selected project even when the chat started elsewhere. A declared subproject inherits applicable Git-root rules. Read its own sources as well. Show each missing default with `repo-rules show` and ask once how to handle the missing rules. Install only approved rules. Record alternatives, deferrals or a reason for non-development scope in the Plan as described in [references/artifacts.md](references/artifacts.md#repository-rule-intake). Already approved tasks follow their approved Plan.

Repository documents prevail over personal rules. A personal rule may add stricter or orthogonal practices, but cannot weaken, override, or conflict with any applicable repository rule or guidance. A personal rule applies only if its declared scope matches the task. On a conflict, stop and ask the user; do not silently choose one.

### User-change trigger

Treat a user message that corrects, rejects, adds to, or materially changes an approved task fact as a change event. Stop the current phase immediately. Do not update only the document named by the user or continue under stale PRD, Spec, or Plan facts.

An instruction to change something is a change event whether or not it is worded as a correction. This is the case that most often escapes: a task is `in_progress`, implementation is running, and the user reports a defect or asks for something the Plan does not contain — "fix this bug", "this is wrong", "do it this way instead". Because it arrives as new work rather than as a rejection, it is easy to absorb into whatever Step is running and keep going, and then `plan.md` no longer describes what is being built. It is a change event like any other, and the Step you were on does not resume until it is classified.

Classify the change into exactly one of two buckets before editing anything. The question is: Does it change what this task promised to deliver, or only how it is delivered? Read it against the approved goal, requirements, acceptance criteria, and Spec contracts — not against whether it feels like part of the task. When the answer is not obvious, take the work revision: it costs one change-log line, while a version change archives the current version, returns the task to `ready`, and stops implementation until the user re-approves.

| Change | Examples | Required action |
| --- | --- | --- |
| Work revision (default) | wording, an implementation approach within the approved design, formatting, a progress/checklist update, a verification result, a correction that does not alter an approved contract | Update only affected current documents and record one line in the Plan's change log. Keep the current Task version. |
| Task-version material change | a change to an approved goal, requirement, acceptance criterion, scope, architecture/interface/data contract, compatibility decision, risk decision, or standard | Archive the current Task version, update every existing core document atomically to `vN+1`, return the task to `ready`, and record a new approval before implementation resumes. |

For a Task-version change, start from the retained current PRD, Spec (if present), and Plan. Preserve requirements, decisions, constraints, and completed steps that still apply. `version` captures the approved version's identifiable obligations in `old/vN/version.md`. Before approval, explain their disposition in the current Plan's `## Version Inheritance` and link retained or revised items to current headings. Review the meaning and completed-work evidence against the previous version. The approval check verifies coverage and destinations. See `references/versioning-and-recovery.md` for the format, reasons, and approval of a replacement direction.

A completed task is read-only in `TaskFlowDocs/achieved/`: if the classified request belongs to its deliverable, retrieve its complete directory to the active TaskFlowDocs root, record the Todo source and reopen reason, then version and re-approve it before changing core documents or implementation. Create a related task only when the existing-task-first boundary requires one.

### Missing repository rules and personal rules

When a task needs a rule not supplied by the repository, first determine whether the gap belongs in repository-owned governance or a personal rule. Missing shared development discipline belongs in an evidence-based repository document as described above; personal rules are only for a person's stricter or orthogonal habits. Ask no more than three dependency-ordered questions per turn, with a recommendation for each; ask only applicable categories (development process, code, commits/PR, then design by default). A repository-owned source document may be created or changed only with explicit user authorization.

After confirmation, append only the selected personal rule as its own section in `TaskFlowDocs/repository-docs/personal.md` (create that file if absent); the next sync reports it on the session route line. Each section must declare `Scope`, `Repository documents checked`, `Rules`, `Verification`, and `Exceptions / Change control`; commit-related sections also state `Commit format` and `PR checks`. Other `*.md` files beside `index.md` are not personal rules. Record any explicit waiver in the catalog and task Plan; never create an empty placeholder or fabricate repository-owned policy.

A personal rule is a local working rule, not a deliverable: it is excluded from Git, so never commit or push `personal.md`, never include it in a pull request, and never present it as team policy. That exclusion is installed rather than assumed — `hooks/install-git-hygiene` writes the rule into the clone's own `.git/info/exclude` on every session start, so it holds in any repository without that repository committing anything; a host not running the hooks needs one manual `bash hooks/install-git-hygiene`, and the rule never hides a copy that is already tracked. Removing the file from disk stops the next sync from routing it; the location stays cataloged, because the index one clone commits cannot record what another clone has on disk. Anything that must be shared, reviewed, or survive a fresh clone becomes a repository-owned document at its conventional source location under the rules above. Using a personal rule in a task does not make it commit material.

### Reuse downloaded resources safely

Before downloading dependencies or test/build assets, inspect the project's existing resources and the tool's own cache configuration. Reuse an existing download cache only when its tool, version/platform and concurrency semantics fit, and its resolved read/write location is within the authorized scope. Prefer a per-invocation cache setting over changes to global configuration; when only the project is writable, use an appropriate authorized location in the main project rather than creating separate downloads in every worktree. Never silently move, clear, or rewrite a user cache. If no shared location is safe and authorized, keep the task isolated and report the limitation.

Download caches are not installed environments: do not point multiple tasks at the same `.venv`, `node_modules`, mutable build directory or test output merely to save space. Reuse those only when their tool and workload explicitly support it and isolation, version, concurrency and path constraints are verified. In particular, installation commands may remove or mutate their target. Do not equate fewer downloads or a worktree's logical size with measured SSD writes or endurance.

### Todo → PRD → Spec → Plan

**Isolate before the first document.** A task's artifacts are written in Phase 1, not Phase 5, so the isolation has to come first: before creating any `TaskFlowDocs/<slug>/` file or `todo.md` entry, give the task its own branch and its own working tree, and stay in it for the rest of the task. When an archived, committed worktree is safely available, use the explicit reuse handoff below; otherwise create a new worktree as shown.

```bash
bash <taskflow-hooks>/task-workspace start <type>/<slug> <base>
cd "<printed-task-workspace-path>"
```

Select the task's actual target repository and base branch **before creating the development branch and before drafting PRD, Spec or Plan**. Both `start-worktree` and `reuse-worktree start` verify the live remote tip of that base (default `main`). A tracked base may have a different upstream branch name. With ambiguous remotes, identify the target and set `TASKFLOW_BASE_REMOTE`. If the local base is behind, fetch and fast-forward the base checkout with `--ff-only`, then retry. Stop on network errors or divergent history. A repository without remotes can start from a local base. Existing branches resume without a remote check.

A TaskFlow-created branch records its verified base commit in the linked worktree's Git directory. For a Git- or IDE-created branch, the first promotion checks the selected base against its remote and requires that commit to be an ancestor of HEAD. Set `TASKFLOW_BASE_BRANCH` for a non-default base and `TASKFLOW_BASE_REMOTE` for an ambiguous remote. Extra commits on top of the base are fine. Before manually drafting new planning documents, run `TASKFLOW_BASE_BRANCH=<base> bash <taskflow-hooks>/worktree-entry verify <worktree>`. Observable edit hooks stay offline. Established tasks can continue offline.

Provide a stable session ID before starting. TaskFlow uses `TASKFLOW_SESSION_ID`, `CODEX_THREAD_ID` or `CLAUDE_CODE_SESSION_ID`; without a host ID, choose a unique handle and keep it for the session. The creating session is registered. TaskFlow write commands and observable file edits register or reclaim the writing session before proceeding. Read-only queries leave membership unchanged. SessionStart claims automatically where available.

Before an unobserved write or Git update such as a fast-forward or commit, run `bash <taskflow-hooks>/worktree-owner claim --root <worktree>` if you have not already claimed this checkout. When you finish writing and committing, or pause to wait for approval or acceptance, first finish any background writes you started. Then run `bash <taskflow-hooks>/worktree-owner release --root <worktree>` for your session. Claim again before resuming writes. On a busy ledger or pending handoff, inspect the workspace and retry. Other sessions release their own claims. A host Stop event alone does not establish that the session has stopped writing.

One active task, one working tree — not only when several tasks run at once. A working tree can later be reused only after its previous task is archived and the archive is committed, with the handoff below. The base checkout then stays on `<base>` and clean, which is what makes the next task's branch startable at all: `git checkout` refuses to move while a shared file like `TaskFlowDocs/todo.md` carries uncommitted work from a task that belonged elsewhere. `<type>` follows the repository's branch prefixes (`CONTRIBUTING.md`); `.worktrees/` is ignored, so the worktrees themselves never appear as changes. `hooks/task promote` refuses to run outside a task working tree for this reason, and `hooks/task intake` warns when it has written `todo.md` in a shared one.

**Know which working tree you are in, and move the work rather than the rule.** Isolation is a fact about where you are standing, not a promise, and the two are easiest to confuse exactly when work has already started. The base checkout and a task working tree are different directories with different branches, and a file exists in whichever one you are in — an edit made in the base checkout is not "uncommitted work on the task branch", it is work on `<base>` that the task's branch cannot see. So establish it before the first edit rather than discovering it after: `git branch --show-current` names the branch, and `pwd` against the worktree you created names the directory.

Tell the user the actual absolute task worktree path and branch once after creating or selecting it. `hooks/task promote` prints both for this handoff; if Git cannot name a branch, report the detached or unknown state rather than inventing one. Tool output alone does not establish that the user saw it.

If work has already started in the base checkout, move it before continuing:

```bash
cd <base-root>
git status --short                   # what is actually uncommitted here
git stash push -u -m "<slug>"        # -u carries new files; named so it is findable
bash <taskflow-hooks>/task-workspace start <type>/<slug> <base>
cd "<printed-task-workspace-path>"
git stash pop                        # the work arrives as uncommitted changes here
```

Two things that version-control the honest version of this: a dirty base checkout is not a staging area, and a move is not always a copy. Tracked files that are unmodified in the base tree are already on `<base>` — `git stash push` leaves them alone, correctly, because they will be there in the worktree too. What the stash carries is what is genuinely uncommitted, and a stash pop that conflicts is telling you the two trees had diverged, which is a fact to resolve rather than to work around. If the base checkout carries work for a *different* task, that task belongs in its own worktree, and moving it into this one is the wrong repair.

A worktree isolates the work; it does not decide where the commits land. `CONTRIBUTING.md` states that separately, and it is not one question but two independent ones — where a task's own documents go, and where the bookkeeping that belongs to no task goes. Read it there, including the checkable facts that decide it, rather than from a summary here.

Use the selected Todo backend for every idea, request, and imported requirement, whether or not it is ready for planning. Local mode uses `TaskFlowDocs/todo.md`; remote mode uses the selected configured Issue repository. Maintain each item with an ID, status, priority, owner, source, external identifier/link when available, one-sentence goal, task link, next action, and update date. Move it through `inbox → clarified → promoted → in_progress → done/cancelled`.

For batch imports, create or update one Todo item per source requirement before triage; deduplicate only source-identical requirements, retain source identity, and never promote a whole batch as one task. Keep an item in `inbox` while its intent is unknown. Move it to `clarified` only after goal, scope, acceptance, dependencies, size, and applicable repository documents are explicit. On promotion, create `prd.md`, decide whether `spec.md` is required, create `plan.md`, and link the task path back in the Todo item. Do not duplicate requirements or design in the inbox. Enter `in_progress` only after Plan approval; mark `done` only after task acceptance and verification, or `cancelled` with a reason.

Choose the lightest path that preserves traceability:

```text
small, obvious one-file change → direct change + minimal verification
non-trivial task              → planning workflow below
```

TaskFlow is the task-lifecycle and artifact layer, not the expert-capability layer. Before substantive work in any TaskFlow phase, inspect the capabilities currently available in the host environment, including Skills, tools, MCP servers, and Agents, and freely determine whether any can materially improve the current task, artifact, or decision. TaskFlow does not require the selection or use of any particular capability, provider, chain, category, or number of capabilities. When the Agent selects one for use, invoke or load it immediately through the host's supported mechanism before following its workflow or incorporating its output; discovery, listing, or selection alone is not invocation.

Apply this selection process in every phase and every task profile. Use the phase's capability class to decide what help is needed, then choose based on the current host and task. Task profiles define the work and its acceptance criteria. They leave tool selection to this process.

If none apply, continue with the base TaskFlow flow. If an optional invocation is unavailable or fails, continue with the base flow and record the failed or unavailable attempt only when it materially affects the task; block only when the capability is required for correctness and no safe alternative exists. Review successful outputs before incorporating them; raw outputs are not authoritative. When `plan.md` exists, record only actual invocation attempts: for success, record purpose and incorporated conclusions; for a relevant failure, record the failed or unavailable outcome without claiming incorporation. Do not record discovery, selection, or an uninvoked capability as used.

A phase's artifact has an equivalent outside TaskFlow. TaskFlow names these itself, so an available capability rarely advertises "PRD"; match on the concept instead, and consider the class below before writing the artifact unaided. The class says what to look for, never what to use: availability, fit, and the decision to proceed unaided stay yours.

| Phase | Artifact | Equivalent concept class | Consider a capability for |
| --- | --- | --- | --- |
| 1. Define — PRD | `prd.md` | requirements elicitation and framing; divergent exploration; root cause; defect investigation | expanding a vague goal into several directions before converging on one, interviewing the user, refining a vague idea into testable requirements, writing a requirements document; and, when the request is to fix something already wrong, finding out why it is wrong before writing what should be true instead |
| 2. Research — Reference | `reference/` | literature and evidence review | searching external sources, assessing evidence quality, annotating findings |
| 3. Design — Spec decision | `spec.md`, or the recorded `No spec required` | architecture and design specification | writing or reviewing technical specifications and testable acceptance criteria, methodology or architecture design, interface/contract definition |
| 4. Plan — execution contract | `plan.md` | work breakdown and task decomposition | decomposing work into verifiable steps, sequencing dependencies, estimating |
| 5. Build — implement by Plan | the change itself | incremental implementation | language and framework conventions, pattern guidance for the code being written |
| 6. Verify and review | acceptance and findings | testing strategy and code review | designing or writing tests, adversarial review, security or performance review |
| 7. Complete and archive | archived directory, promoted rules | documentation and decision records | writing durable documentation or an ADR, recording the decision trail |

Before drafting PRD, Spec, Plan, or Test, inspect the capabilities actually available in the current session: applicable skills, tools, MCP tools, and agents. Decide whether a candidate can help form a requirement, design decision, implementation step, or test. Use a suitable candidate; background lookups alone do not establish phase use. If none fits, record where you checked and what you found before writing. Use `hooks/task unaided <stage> --considered "<concept class>" --checked "<actual availability source>" --none` if you found no candidates. If you considered candidates, replace `--none` with one `--reject "<capability name>" "<why it does not help this stage>"` per candidate. The Plan's `## Skills / Tools Used` reports the outcome for each required stage, including Test even when there is no separate test step. For an unaided phase, write an `Unaided — …` line with its recorded concept class. See the [Plan artifact format](references/artifacts.md#plan-outline). Unaided remains available with concrete work according to the artifact guidance below.

For a stage record, identify the class served and the specific part of the artifact or decision the capability helped produce. A source lookup may establish the current behavior. A workspace operation may isolate edits. A test runner may confirm a result. Record those contributions in the task's facts, references, workspace, or verification as appropriate. If the Agent frames the requirements, designs the solution, sequences the work, or designs the tests itself after using those inputs, record that phase as `Unaided`. Review this distinction before asking for approval.

When a capability was actually used but the host could not observe its invocation, record `hooks/task declared <stage> --capability <name>` and a stage-tagged Plan line starting with `Declared` and the capability name in backticks. This is a declaration, not host-observed evidence; never use it for a capability that was merely listed or selected. See `references/runtime.md` for conflicts and limits.

For an admitted TaskFlow task whose deliverable is research, a decision, or an experiment, suggest the [planning profile](references/artifacts.md#research-decision-and-experiment-plans). Open questions, options, or decision criteria call for the divergent exploration class before drafting the PRD. Use the same phase capability process above. If a suitable capability helps, record which option, assumption, or counterexample changed a requirement, comparison, or test. Place reviewed decisions in the task PRD and supporting work under the task's `reference/` when needed. If the design is clear, proceed to planning. If no available capability fits or helps, use the profile's built-in method and record the phase outcome through the same process.

Use the built-in method while drafting each applicable artifact. Before requesting approval, start from the task documents and read the first executable Step as a fresh executor would. Resolve any missing input, comparison rule, expected result, or stop condition that would force the executor to ask the author. Record the check in `## Plan Review`.

**The first body write of each stage document is gated.** Before invoking a capability, run `bash <installed-taskflow>/hooks/capability-context stage <worktree> <task-id> <PRD|Spec|Plan|Test> <session-id> <selected-capability>`, using the session ID delivered by SessionStart. The recorder binds the selected successful invocation to the task, version, stage and session captured when the call started. Ordinary lookups and execution results stay with the relevant facts, references or verification. For Test, run `bash <installed-taskflow>/hooks/capability-context release-test <worktree> <task-id> <session-id>` after its invocation. If the host does not expose both identities, use `task declared` for an actually invoked capability or `task unaided` when none applies.

Before requesting Plan approval, fill the actual contribution and artifact location, then run `bash hooks/task contribution <PRD|Spec|Plan|Test>` for each required stage. The command matches the recorded capability and validates the current artifact using the same check as approval. Copy the suggested row format if needed, then replace the heading and contribution with the actual values. Keep an Unaided stage out of `## Capability Contributions`.

`## Skills / Tools Used` is a report of what happened. Record the actual phase choice there. For an observed or declared capability provide its contribution and a current artifact heading in `## Capability Contributions`. Before requesting approval, review the contribution against the artifact. If a draft records an auxiliary operation as a phase capability, use `task correct-stage <stage> --reason "<reason>"` from the current task worktree. Then select again or record Unaided and update the Plan. Earlier observations and correction reasons remain in the ledger. See `references/artifacts.md` and `references/runtime.md`.

For a non-trivial task:

```text
planning → ready → in_progress → checking → completed
    │                         │
    └──────── blocked ◄────────┘
```

- `planning`: requirements, evidence, design, or applicable repository documents are still being clarified.
- `ready`: PRD, required Spec, and Plan are complete and awaiting user approval.
- `in_progress`: the user approved the current Task version; implementation is allowed.
- `checking`: implementation is done and acceptance/quality verification is running.
- `blocked`: a concrete blocker is recorded with reproduction, attempts, and needed input; resume the prior phase when cleared.
- `completed`: acceptance and verification passed. Execute the archive transaction defined in **Complete and archive** below. If any part fails, leave the Todo item not `done`, record the blocker, and do not claim archival completion.

`ready` is not approval. Do not implement until approval is recorded in `plan.md`.

## Phase routing

### 1. Define — PRD

Create `prd.md` before implementation for a non-trivial task. It must state:

- Goal and user value;
- confirmed background facts;
- requirements;
- observable acceptance criteria;
- whether any conclusion depends on a fact from outside this repository, in `## External Facts`;
- in-scope and out-of-scope work;
- risks, deferred items, and only blocking open questions.

`## External Facts` is answered once, and `hooks/task approve` reads it: `- Depends on external facts: no` needs a `- Why not:` line, and `yes` needs at least one `- Source: <absolute http(s) URL>` with a `- What it settled:` line saying which conclusion that source changed. The question is whether a conclusion could be falsified by something outside this repository — a version, a specification, someone else's documented behaviour. Code that is only in this repository, and facts only this repository can settle, belong in `## Reference Pointers` instead. Answering `yes` is a commitment to go and look, not a note that looking might be useful: the phase table's `searching external sources` is what that answer invokes, and a `yes` with no source behind it is refused. Most tasks here are internal and answer `no`; the field exists so that answer is a decision rather than a default. **Searching is allowed.** When you think a fact might live outside the repository, go and look — a built-in search or fetch, an MCP tool, or a CLI run through `Bash` all count, and whichever you reach for is recorded for you in `taskflow/external`. Reaching for one is never a boundary crossed and never wasted work; the only thing checked is that a `yes` has a lookup behind it.

Record which repository documents were inspected and which apply. If remote PR-rule discovery was attempted, record its sources, result, and incorporated conclusions without storing sensitive payloads.

**Before this phase converges, ask where the answer comes from.** A requirement earned from memory is indistinguishable, in the document, from one earned by looking — and everything this phase is told to inspect is inside the repository, so nothing here prompts the question. Ask it once, explicitly: *which of these conclusions would a reader have to check against something outside this repository* — a version, a specification, another project's documented behaviour, a price, a limit. When the answer is none, say so in `## External Facts` and point at where the reasoning is settled inside the repository; when it is not none, go and look before writing the criterion, and the lookup is recorded for you. If looking is what the criterion needs, look: you are allowed to search, and nothing about this workflow treats a lookup as scope creep. A `yes` with no lookup behind it is refused by `task approve`, which is the whole point: the field records a decision, and the record makes the decision checkable. Do not answer `no` because the work feels internal — that is the default this question exists to displace.

Expose assumptions and turn vague requests into testable criteria using the approach that best fits the task. When research or data analysis informs a material decision, propose the [research evidence workflow](references/artifacts.md#research-evidence-in-planning) before drafting the PRD. Do not silently decide product, compatibility, or risk questions owned by the user.

**When the request is to fix something already wrong, find out why before writing what should be true.** A defect request is not a feature request with a different subject line. Its requirements come from an explanation of the current behaviour, and without one the only requirements available are descriptions of the symptom — which is how a task ends up delivering a marker beside the defect instead of a change to it. So a task promoted with `--kind defect` opens this phase by invoking a capability of the investigating kind (`root cause`, `defect investigation`), or by recording where it checked for that class and why no available candidate applies using `task unaided PRD`. `hooks/task approve` refuses a defect task's PRD that does neither.

**What that capability does is not specified here, and that is the point.** Reproducing first, tracing a value back to where it was produced, one hypothesis at a time, a red-green pair — this workflow takes no position on any of it. TaskFlow is the lifecycle layer, and it selects and records capabilities rather than reimplementing them; a debugging method written into this file would be this file doing another layer's job, and worse than that layer does it. The obligation here is only that the investigation was named, so that the phase has something to have come from.

**When the goal or the approach is not yet settled, diverge before you converge.** Writing requirements is a converging act: it picks one reading of the request and turns it into criteria, which quietly discards the readings not yet on the table. So when the request leaves the target or the way to reach it undetermined, or more than one workable direction exists, this phase opens with the class above — `divergent exploration` — before `prd.md` is drafted. The condition is the state of the request, so it is answerable from what you have: a request whose goal and approach are both fixed converges directly, and one that is still an idea does not. What the class produces is candidate directions and the trade-offs between them, for the user to choose from; only the chosen ones become requirements, and the rest are recorded as out-of-scope or deferred so the discarded ground is visible rather than lost. As with every class in the table, this names what to look for and never what to use — availability, fit, and the decision to proceed unaided remain yours, and an unaided PRD is a legitimate outcome recorded as one.

### 2. Research — Reference (optional)

Use `reference/` only when external evidence, codebase investigation, experiments, or papers materially affect the decision. Preserve external originals; write conclusions, source status, and links in team-maintained notes. If `reference/index.md` exists, treat it as navigation, not a second requirements source.

For a task that selects the research evidence workflow, mark its PRD and record reviewed findings in the task's evidence index. Use existing materials and available capabilities. In the PRD, explain the question or acceptance decision each finding informs. In the Spec, explain its effect on the method or design. In the Plan, explain its effect on execution, verification, or the decision to stop. For an open question, record its impact and how to verify it. Only marked tasks run the evidence check at approval.

Agent suggestions may mark evidence as candidate. Only the Primary Agent or user confirms `verified`, `rejected`, or `superseded` status.

### 3. Design — Spec decision

**Re-ask the external-facts question here, because this is where it can change.** Phase 1 answered it against the request; this phase answers it against the contract. Defining an interface, an error semantic, or a compatibility boundary is exactly when a "we are only changing our own code" reading stops being true — a status code another service must accept, a field a plugin manifest must declare, a version an operator must install. If Phase 1 answered `no` and this phase turns out to depend on something outside, say so rather than proceeding: the answer changes, `prd.md` changes, and any lookup made now is recorded like any other. Searching to settle it is allowed here too — defining the contract is exactly when a lookup is most likely to be needed, and reaching for one now is not a late admission that Phase 1 was wrong.

Classify the task before planning. **The first question is not how many files change — it is whether the change crosses a layer boundary.** A one-file edit that changes what one layer hands to another is a large task; a five-file edit entirely inside one layer's private implementation need not be.

- Large: the change crosses a layer boundary — it alters an interface, a data flow, an error contract, a compatibility decision, or what one component may assume about another. Also large: several sessions, or roughly more than 30 minutes. `spec.md` is required.
- Small: **all three** must hold — no cross-layer contract changes, no external interface changes, and the result is verifiable from inside one layer. Only then may `spec.md` be omitted.

File count and elapsed time are supporting signals, never sufficient on their own. The case they miss is the expensive one: a single edited file that quietly redefines what the next layer can rely on, which is exactly the change that needs its contracts written down first.

When omitted, put this exact decision in `plan.md`:

```text
No spec required — <brief reason>
```

For a large task, `spec.md` records architecture boundaries, responsibilities, data flow, interfaces/events/database contracts, invariants, compatibility, error semantics, design trade-offs, code patterns, and testing constraints. **The architecture sections are the task's model of what each layer is for**, and they are what lets a coarse requirement be traced to the layer that owns it — see `references/artifacts.md` for what those sections must answer. A multi-capability task may place a Capability Map in `prd.md` scope/overview or `spec.md` module boundaries; do not create multiple root-level Specs by default.

### 4. Plan — execution contract

Create or update `plan.md`. Route generic planning outputs such as `TaskFlowDocs/plan.md` into this task's `plan.md`; retain unpromoted Todo intake in its selected local or remote backend. Each Step should include:

- goal;
- dependencies;
- files likely touched;
- implementation checklist;
- acceptance;
- focused verification command or manual check;
- rollback point;
- status: `pending | in_progress | done | blocked`.

The `Implementation checklist` is a checkbox list, not prose. A Step cannot be marked `done` until every required checkbox is checked and focused verification passes.

A `## Change Log` in `plan.md` records work revisions — wording or approach changes, progress, results, and other updates that do not alter an approved contract. Append one line per revision and keep the current Task version. Only a Task-version material change bumps `vN`, updates every core document atomically, and returns to approval. Do not treat a wording or approach clarification as a Task-version event.

Include checkpoints after meaningful groups of steps. Record risks, deviations, verification results, review findings, and unresolved follow-ups. `Skills / Tools Used` is required: stage-tagged invoke or Unaided lines as each document starts (see the capability section); do not leave the section blank. `task approve` rejects missing stages and unqualified stage Unaided lines.

**Before requesting approval, read `## External Facts` one last time against the Plan.** The Steps were not written yet when Phase 1 answered, and they are where a task most often discovers it needs to know something the repository does not contain — a tool's actual behaviour, a format another project defines, a limit that is not documented here. A `yes` must have its lookups already done and recorded, because `task approve` refuses one that does not; a `no` must still name where the work is settled inside the repository. If this pass changes the answer, change `prd.md` and note it in the change log rather than approving a document whose facts section no longer describes the work. And when a Step turns out to rest on something only the outside world can settle, stop and go and look: searching mid-task is allowed, and it is recorded wherever it happens.

**Before Plan review, open the contribution rules in the selected checkout and map them to Steps and acceptance. When `CONTRIBUTING.md` declares `## TaskFlow required checks`, record each rule in `## Repository Rule Checks`. An applicable rule needs a verification method and existing Step for every declared target. Explain any rule outside the task's scope. Approval records the planned coverage and completion checks the actual evidence. Follow [artifacts.md](references/artifacts.md#declared-repository-rule-checks) for the exact fields.

Then review the Plan itself, decide whether it solves the problem, and write the judgement into `## Plan Review`.** This is the last point where a Plan error costs a paragraph instead of a re-plan: approval is what locks the document, and every later state — `in_progress`, `complete`, the archive — sits behind it. Phase 6 reviews the code and the acceptance, and by then the approval has already made the Plan authoritative.

**The review is three passes over the Plan, in this order, because each one needs the previous one read.** Answer nothing from memory of having written the Plan — writing it is what makes the gaps invisible.

1. **Coverage, criterion by criterion.** Take `prd.md`'s acceptance criteria one at a time and name the Step that delivers each one. Write that mapping into the Coverage line rather than "all covered": a map can be checked by the reader and a claim cannot. A criterion with no Step, or one whose Step only partly delivers it, is a finding.
2. **Each Step's Verification against its own Acceptance.** For a Step, ask what would have to be true for its `Verification` to pass while its `Acceptance` is false. If such a case exists, that Verification does not verify that Acceptance — it is a check that will report success for a different reason, and the Step will be marked done on it. "Tests pass" against "the merged branch is deleted" is the shape; the finding is the gap between what the command proves and what the Step promised.
3. **The intended edits, read for what they touch.** Go through the Steps for any whose work is to change something another check reads — a fixture, an expected value, a serialized form, an intermediate output. Each is either the legitimate case Phase 5 permits or the workaround it prohibits, and the review says which; a Step that cannot say which layer owns the change is the second.

**A finding is fixed before the verdict, not reported instead of it.** Revise the Plan and start again at 1 — the review is of the Plan as it now stands, and a Plan revised halfway through has not been reviewed in the form being approved. Answer `- Verdict: needs revision` when the change is not yours to make: the finding overturns an approved requirement or needs a decision from the user. That verdict stops the approval, so it means "I will not ask for approval until this is settled", never "I will fix it next".

**The review is a judgement, and it has a consequence.** Answer the three passes, then decide: does this Plan actually solve the problem `prd.md` states? Say so in one line, `- Verdict: sound` or `- Verdict: needs revision`. A verdict of `needs revision` **stops the approval** — `task approve` refuses it — so the review is not a field filed beside a document that gets approved anyway. Without that, "reviewed" and "reviewed and found wanting" would both reach `approved`, and the section would be a formality with better vocabulary.

`task approve` refuses a section that is absent, empty, or answers fewer than all four lines:

- **Coverage** — which Step covers each acceptance criterion in `prd.md`, and any that none does.
- **Verifiability** — whether each Step's `Verification` can actually verify its `Acceptance`.
- **Layer ownership** — whether any Step makes a later check go green by editing what it reads.

What the passes cover is fixed; who makes them is not. If a capability covers plan review, invoke it the way the other phases invoke theirs and record it in `## Skills / Tools Used`. If none does, the model makes them itself — it reads the Plan itself and records the finding with the stage's actual candidate check. What is not acceptable is approving a Plan that nobody read.

Record approval as:

```markdown
## Approval
- Status: approved
- Approved by: <user / role>
- Approved at: YYYY-MM-DD HH:mm +08:00
- Approved version: v1
- Approved scope: PRD / Spec / Plan
```

After the user has approved, write those five fields with `task approve <task-id> [approver]` (default approver `user`). The hook only transcribes the decision you already have; it does not approve on its own. Hand-edit the block only when the hook is unavailable.

### 5. Build — implement by Plan

Before the first edit, confirm the task's working tree is still the one you are in — isolation was established in Phase 1, before the first document, and this phase only carries it forward. If it was skipped, do it now before editing, following the move procedure under **Isolate before the first document**: `bash <taskflow-hooks>/task-workspace start <type>/<slug> <base>`, then carry the uncommitted work across rather than re-doing it. Read the applicable repository guidance first — `CONTRIBUTING.md` names the branch prefixes and the base-branch rule; follow it when the repository states one, and otherwise branch as `<type>/<description>` off the intended base. Record the branch and worktree in `plan.md` when they are not obvious from the task directory.

Local tasks and promoted remote tasks retain references in `TaskFlowDocs/todo.md`, so merging parallel branches may touch that file even when the branches share nothing else. TaskFlow installs a per-entry Git merge driver for it (see [runtime.md](references/runtime.md)); merge the branches locally so it runs, and expect an ordinary content conflict when a pull request is merged in a hosting web UI.

When a merge or rebase you run hits a conflict, stop and put both sides in front of the user, who decides what to keep; do not silently choose one. Record that decision in the task `plan.md` before continuing. An automatic merge needs no action. A conflict on a pull request merged in a hosting web UI is outside this rule — that path is resolved on the platform, not by the Agent.

After approval, read `prd.md`, `spec.md` if present, `reference/` if present, and `plan.md`. Implement one focused Step at a time. Keep changes within the PRD scope and current Spec contracts. Update `plan.md` after each meaningful Step and run its smallest useful check.

**Keep a Git rollback point for each Task version.** `task promote` records the starting commit for v1; `version` verifies the current version and records the next starting commit. Before a version transition, `task complete`, or direct `archive`, commit all changes outside this task's `TaskFlowDocs/<task>/` and `TaskFlowDocs/todo.md`. This includes README and other design files outside those two paths. A version with only those task records needs no empty commit. Commit earlier when the impact of a coherent change makes an additional rollback point useful. Never stage, commit, or delete another person's files merely to pass the check. The check includes staged, unstaged, and untracked non-ignored files; it refuses index flags that hide tracked changes, and ignored files are outside its view. A missing baseline, missing commit, rewritten history, or unrelated uncommitted files blocks the transition and must be resolved without inventing a baseline or discarding work. The baseline is local to the task worktree; it does not prove authorship, preserve ignored files, or guarantee that a later squash or rebase retains the commit. Non-Git tasks retain the existing workflow.


**A failure is fixed in the layer that owns it — never by making its output look right to whatever layer reads it next.** Adjusting an intermediate value, a serialized form, a fixture, an error message, or an assertion's input so a downstream check goes green is not a fix; it is a false claim that the layer below is correct, made in the one place nothing checks. This is goal deception, and it is prohibited however small the edit and however passing the suite afterwards.

The reason is that a symptom's location and a failure's location are different facts. The check that goes red sits where the wrong value was *noticed*; the defect sits where it was *produced*. When the producing layer is not understood, the noticing layer is the only place that looks available, and editing what sits between them is the shortcut that appears to work. That is why the architecture sections of `spec.md` are required before a cross-layer change: they are what makes the producing layer findable.

When a layer's behaviour genuinely has to change, change that layer and its own acceptance criteria and tests in the same Step. If the change makes an existing downstream expectation wrong, the expectation is part of what the task delivers and is updated deliberately and visibly — not quietly adjusted to keep the old check green.

If an approved goal, requirement, acceptance criterion, scope, or Spec/architecture contract changes materially, stop implementation, archive the old logical version, create the next Task version, update all existing core documents atomically, and return to `ready` for approval. A change to implementation wording or approach within the approved design is a work revision: update the affected documents and add one change-log line, without a new Task version.

**An instruction that arrives mid-Step and is not the Step itself — a defect reported, a different approach demanded, "fix this first" — goes through the User-change trigger before any of it is implemented.** Report the finding and classify it while the Step is still open; do not finish the Step first and classify afterwards, because the edit is what makes the work invisible. A defect in code this task wrote is usually a work revision; a defect that shows the approved approach cannot meet the acceptance criteria is a material change, and the difference is the question the trigger asks.

The same rule applies when the applicable repository-document contract changes materially: archive the prior Task version first, update `prd.md`, `spec.md`, and `plan.md` atomically, return to `ready`, and obtain approval before implementation. Never extend a `completed` task in place.

If another tool or Skill creates files or conclusions, review and route only incorporated facts before treating them as task facts. Do not let automation skip approval, expand scope, delete history, or write secrets.

### 6. Verify and review

Enter `checking` only after implementation is complete. Verify in this order:

1. changed-file scope and Git/file archive state;
2. any conflict raised by a merge or rebase in this task: resolved as the user decided and recorded in `plan.md`;
3. every PRD acceptance criterion;
4. Spec contracts when `spec.md` exists, or the `No spec required` rationale;
5. Plan steps, deviations, rollback points, change-log entries, and follow-ups;
6. relevant evidence in `reference/`;
7. project lint, type checks, unit/integration/end-to-end tests as applicable;
8. debug code, temporary bypasses, uncovered branches, and unrelated changes;
9. **what the change touched to make the checks pass**: every modified intermediate value, fixture, or existing expectation named in the diff, with the layer that owns it and why the new value is right rather than convenient. An entry here that cannot say which layer owns the change is the shape a layer-crossing workaround takes.

Record each command and result in `plan.md`. Distinguish pre-existing failures, newly introduced failures, and environment failures. A test pass does not replace product acceptance — and a green suite reached by editing what sits between a defect and its check does not count as either.

**Reading the ceiling on this rule.** The two hard prohibitions never reach these, which are legitimate and must not be dressed up as violations: a test that was wrong about the contract, a fixture that encoded an assumption the Spec has now changed, and an expectation that the approved requirement genuinely redefines. Each is a deliberate, visible change to the layer that owns it, recorded under item 9. What is prohibited is the quiet version of any of them — editing the thing a check reads, saying nothing, and letting the green be the only statement made.

### 7. Complete and archive

The archive transaction below is the single definition; `artifacts.md` and `versioning-and-recovery.md` reference it rather than restate it.

Run it as one command: `hooks/task complete <task-id> --user-accepted`. It checks the gates, marks the documents `completed`, and hands over to `hooks/archive`, which moves the directory and closes the Todo entry. Doing the steps by hand is what the collapse looked like — the same three gates live in `complete`, and a hand edit of two `> Status:` lines followed by `hooks/archive` used to skip all of them.

**Run it before the merge, not after.** The transaction reads the working tree and never consults the base branch, so nothing about it waits for a pull request to land. The order is: finish and verify, `hooks/task complete`, then commit the code, the documents and the archive together on the task's branch, push, and open the pull request. Archiving after the merge is the mistake to avoid, because the moved directory and the rewritten Todo entry then exist on no branch — and the only ways to land them are the two `CONTRIBUTING.md` forbids: a push to the base outside any pull request, or a second pull request carrying nothing but bookkeeping. The retention guidance `complete` prints is about the **worktree**; it does not change when to archive.

Before that command, confirm all acceptance criteria pass, verification is recorded, the current Task version is consistent across existing core documents, unresolved items are explicit follow-ups, and no other agent is writing core documents. What the command performs: mark the task `completed`, move the entire directory, update the linked Todo item's `Task:` path to `TaskFlowDocs/achieved/<task-id>/`, close it, then verify the active path is absent, the achieved path exists, and the achieved root PRD and Plan both say `completed`. If any part fails, record the blocker and do not claim archival completion.

**`hooks/archive` refuses an unfinished task on its own.** It requires the Plan's `## Approval` to say `approved` for its current `> Task version:` with an approver other than `pending`, no unchecked `- [ ]` item, and every Step block closed — a Step is closed when it says `- Status: done`, and nothing else counts. That last one is a whitelist, and deliberately: it used to name the three words that meant unfinished, so any word it did not know (`completed`, a misspelling, an empty value, a missing line) read as finished and archived a Plan that was not. `hooks/task progress` has only ever accepted `pending|in_progress|done|blocked`, so `done` is the one word an author can write that means closed, and the two now read the same rule from both sides. The three gates are the same ones `complete` applies, applied again where the move happens, because `archive` is also runnable by hand. All of them are checked before the directory moves, so a refusal leaves the task active, the Todo untouched, and `achieved/` without it.

**Closing the entry is part of the transaction, not a later tidying pass.** `hooks/archive` reduces the linked entry to the fields triage still needs — its heading plus `ID`, `Status`, `Goal`, `Task`, `Next action` — because a finished entry had become 78% of the file: eighty-five of them held 89 KB of the 114 KB `todo.md`. `Priority`, `Owner`, `Source`, `External`, `Added`, `Updated` and the free-form prose under any field go. A live entry keeps every field; only a closed one is reduced, and only `hooks/archive` does it, so `task next`, `task state` and `task reopen` never see a shortened entry they write to. An entry with no achieved plan.md to link — `- Task: Not promoted.`, or a `Task:` that is prose rather than a path — is left exactly as it is, because the prose has nowhere to go and cannot stay where it is: a `## Todo Record` heading at column 0 inside an entry is a new section to every hook that splits on `## `.

**The prose moves rather than disappearing.** Every non-blank line in the entry that is not a field line, plus the value on a `- Notes:` line, is appended to the achieved `plan.md` under `## Todo Record`, grouped by the field it followed, before the entry is rewritten. It is not a duplicate of the archived documents — measured over 195 sentences, 2 appear verbatim in the Plan — so it is the only copy of the analysis that produced the task, and it is carried verbatim rather than summarised. A reopened task reads its history there.

**The backfill is checked, not blind.** An entry written before the `- ID:` field existed carries its ID in the heading only, and `task get` could not reach it. `hooks/archive` adds the line when the heading starts with `TF-yyyymmdd-…` or `T-yyyymmdd-…` **and** no entry in the file already holds that ID — the old numbering ran per day-of-work and was reused, so seven of this repository's 19 heading IDs name a different entry today. A heading whose ID is taken keeps no ID line.

Treat achieved tasks as read-only in place. A later request that belongs to one must first retrieve the entire directory to the active root, record the Todo source and reopen reason, create a new Task version, and obtain approval. Stage the retrieval before reading full archives: read `old/vN/version.md` change summaries and the achieved `plan.md` first, then read a full archived document set only when the current documents or the version summary require it. Create a related task only for a new independent outcome or different owner/accountability.

After completion, promote only verified, cross-task rules into the project's shared specification/guides. Leave task-specific decisions, personal preferences, unverified ideas, and temporary workarounds in the task artifacts.

**Keep or remove the working tree independently of its branch.** Once a task is archived and the archive committed, an idle linked worktree may be kept for a later task. Reuse it only through the explicit handoff, once the last participating session has released it with `bash <taskflow-hooks>/worktree-owner release --root <worktree>`. A clean Git status alone cannot establish availability. Automatic discovery and explicit handoff verify that the committed archive belongs to this worktree. A legacy detached archive can qualify through an exact local archive ref, this checkout's Git history and a trusted idle record. The handoff also checks ordinary and ignored files, submodules, hidden index flags, base and branch identity, and protects ignored files from checkout overwrite. It preserves the old task's capability and external-evidence ledgers separately from the next task, retains version baselines, and stops with a recovery record if interrupted. Never reset the old branch or create a new task from its tip: verify the current base, detach at that exact base commit, then create the new branch at the same commit. The old archive remains reachable through a local Git ref. A new task starts from the verified base even when the archive commit is outside that base's history.

Run `bash <taskflow-hooks>/reuse-worktree start <archived-task-id> <new-branch> <base-branch> auto --root <worktree>` from outside the worktree. The handoff checks the selected remote base and claims the released tree under the ledger lock. Start and resume move the worktree to a sibling directory named for the branch's task slug (`feature/example` becomes `example`); an occupied target stops the handoff. Use the printed path after success. A pending handoff blocks TaskFlow writes; inspect `git worktree list` and use `bash <taskflow-hooks>/reuse-worktree recover --confirmed-idle --root <existing-worktree-path>` to restore the old task and path. Save the printed snapshot ID; to return to an old task after archiving and committing the current one, run `bash <taskflow-hooks>/reuse-worktree resume <current-archived-task> <old-task> <old-branch> <snapshot-id> --root <worktree>`. Resume recreates a missing original branch from the verified snapshot commit and refuses an existing branch at another commit. A verified rollback restores an existing trusted release when it can verify the original checkout and ownership record. Use the TaskFlow handoff to keep the per-worktree evidence attached to the right task. Submodules and nonstandard linked Git layouts are currently refused. If a process was killed leaving `.ledger-lock`, verify no writer is running before removing the stale lock. A killed task transaction may leave a writer token inside it; inspect that directory and remove only the verified abandoned token before removing the empty lock directory; preserve handoff journals and snapshots.

Use `worktree-owner status --root <worktree>` to inspect holders and the reason for an unknown or stale record. A Git-only move preserves a trusted release if the registered location is the only change, the previous location is gone, and no session is recorded. Choose another tree if any session remains. If reuse is necessary and a holder forgot to release, verify that particular session has stopped, then use `worktree-owner forget --session <id> --observed <token> --confirmed-idle --root <worktree>`. A resumed session or other membership change invalidates the token. Repeat the inspection for each abandoned holder. Missing or stale releases require independent idle confirmation before adding `--confirmed-idle` to start/resume. Old trees first observed with no trusted baseline stay unknown after the last known session leaves. Locks, dirty files, pending handoffs and active holders still block reuse. Ownership covers participating sessions. Check any known external writer separately.

To prepare an archived worktree for local branch cleanup before reuse, commit the archive, let every session release, and run `bash <taskflow-hooks>/reuse-worktree park <archived-task-id> <base-branch> --root <worktree>`. Under the worktree lock, `park` checks archive ownership, idle state and containment in the verified base. It retains the old evidence, keeps the archive commit reachable, and detaches at the archive commit while preserving the release.

A completed, merged task's local branch still needs its own cleanup. Use the verified containment and checkout from `park`, or establish the same facts after a completed reuse handoff. With the user's existing deletion authorization, use `git branch -d <branch>` and verify the result. Do not infer containment solely from `-d`, which can check the branch's upstream rather than the intended base. If ancestry cannot be established (including a squash or rebase) or Git refuses deletion, keep the branch and report it; never force deletion. Do not ask again for authorization already given. The worktree can remain in place for reuse regardless of whether its former branch can be removed.

Removing the worktree is an alternative only when authorized: verify the remote base, working tree, untracked and ignored data and any retained task records first, then `git worktree remove <path>` and clean up a verified merged branch with `git branch -d <branch>`. Never force removal. `hooks/repository-check` reports candidates and uncertainty; it neither deletes nor proves that a worktree is safe to reuse.

Host/harness hooks may run as side effects during the flow but are bounded by [runtime.md](references/runtime.md): they never write core documents, never approve, and only update Todo triage metadata or inject derived context. Do not let a hook's presence skip the approval gate or expand scope.

Publishing, merging, deployment, or delivery processes managed by other tools are external to this framework. They may be not applicable and do not replace `completed` or `TaskFlowDocs/achieved/`.

## Sessions and collaboration

**Write the resume entry before you leave a task unfinished.** `sessions.md` is what a later session reads to pick the work up, so it is not left to a judgement about whether continuation "seems useful": if the session ends while the task is not `completed`, write the current entry's `Last completed` and `Next step` before ending it. That condition is the whole trigger, and it is checkable — the task's own phase answers it. A task that ends `completed` needs no entry; a task that ends `blocked`, `planning`, or `in_progress` does. The SessionStart hook maintains the mechanical fields of the selected task's session entry — session id, agent, availability, timestamps, directories, Task version/phase — so normally you add `Last completed`, `Next step`, and `Notes`, and you remain the only writer that closes an entry. If no hook wrote an entry — hooks are optional, and an environment without them runs the same flow — create the file from the Session outline in [artifacts.md](references/artifacts.md) and fill the entry yourself. Never treat the hook's entry as progress: `plan.md` stays authoritative for steps and verification. The file is clone-local — a session id, a working directory and `Session availability: local-only` describe the machine that wrote them — so it is never committed, and `hooks/install-git-hygiene` keeps it out of `git status` by writing a rule into the clone's own `.git/info/exclude` rather than into a tracked `.gitignore`.

Only one named owner may write `prd.md`, `spec.md`, `plan.md`, or `reference/index.md` at a time. Agents may read in parallel and produce independent research/review notes. The Primary Agent or user merges conclusions, changes Task version, records approval, and changes the phase. On handoff, the old owner updates `sessions.md` and `plan.md`; the new owner reads the current artifacts before writing. If a task has multiple agents, designate at most one `Primary` session.

## Safety and scope

- Do not delete, overwrite, commit, push, or archive user files unless the task and user authorization allow it.
- Do not put secrets, tokens, private data, or unauthorized sensitive material in any task artifact, snapshot, or patch; use redacted placeholders.
- Restore historical file versions only in a new temporary restore root; never overwrite the current task directory.
- Design documents may stay out of Git: file-mode `old/vN/` archival remains a valid recovery store. See [versioning-and-recovery.md](references/versioning-and-recovery.md).
- Host/harness hooks may update Todo triage metadata, deterministically maintain repository-document index metadata, and inject derived session-start routing/state context, but never create, rewrite, or delete core task documents or source policies, and never approve. See [runtime.md](references/runtime.md).
- Other tools are allowed to manage their own configuration and lifecycle. This skill only specifies how their task-related outputs integrate with this framework.
- A task ID is `YYYY-MM-DD-short-slug`; keep it stable after creation. Resolve same-day slug collisions with a suffix or a more specific slug. Create a new related task only at the outcome/ownership boundary defined in Existing-task-first selection.

## Supporting references

Read these only when needed:

- [artifacts.md](references/artifacts.md) for compact templates and output routing.
- [versioning-and-recovery.md](references/versioning-and-recovery.md) for Task versions, `old/`, Git/file archives, and safe restoration.
- [runtime.md](references/runtime.md) for host/harness hooks (Claude Code, Codex), single-command transitions, and `hooks/` layout.

## Verification

Before declaring a task complete, confirm:

- [ ] Required artifacts exist (`prd.md`, `plan.md`; `spec.md` when large).
- [ ] Current Task version and state are consistent.
- [ ] User approval is recorded before implementation.
- [ ] Every Step has acceptance, verification, and rollback information.
- [ ] Validation results and failure classification are in `plan.md`.
- [ ] Scope, sensitive-data, and concurrent-write checks passed.
- [ ] Completion gates passed before moving to `TaskFlowDocs/achieved/`.

## Optional diagnostics

When a user asks to enable, disable, or export TaskFlow diagnostic logs, run the installed plugin's `hooks/diagnostic-log` from the affected repository. Derive the plugin root from this skill's installed `SKILL.md` location, not from the user's repository. Use `enable`, `disable`, or `export <new-local-file>` respectively. Logging is off by default and does not upload. Logs contain only allowlisted event categories, results, timestamps and fixed capability categories; they exclude prompts, commands, paths, code, personal information and tool outputs. Recording is asynchronous and can lose events. Fixed skill-name mentions in shell commands are classified without retaining commands; mentions do not prove a successful read. An absent event does not prove that a capability was not used or explain the model's decision.
