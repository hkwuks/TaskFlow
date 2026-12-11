# Task artifacts and routing

Use this reference when creating or reviewing task documents. The task directory is `TaskFlowDocs/<YYYY-MM-DD-short-slug>/`.

`TaskFlowDocs/repository-docs/index.md` is the authoritative routing and check record for repository rules, repository guidance, and personal rules. Maintain or read it first, route by phase, load the listed authoritative sources, then record selected paths and incorporated conclusions in `plan.md`. Repository documents prevail over scoped personal rules.

If a task needs a rule the repository does not supply, first classify it as shared governance or a personal habit. **The plugin ships a default for the two shared documents a new repository never has**: `hooks/templates/CONTRIBUTING.md` and `hooks/templates/CODE_STYLE.md`, reachable through `hooks/repo-rules show <name>`, which prints one and writes nothing. `hooks/repo-rules create <name>` installs it and refuses when the file exists; `hooks/repo-rules check` names any line where an existing rule would disagree with this workflow, hedged as *possible* because the match is by keyword. Show, then ask, then write — in that order, never merged. For code, testing, build or CI work, derive missing `CONTRIBUTING.md` and `CODE_STYLE.md` from repository evidence, ask at most three dependency-ordered questions per turn for undecidable policy, and require explicit approval before either becomes binding. Draft `ROADMAP.md` only from confirmed product direction and other repository documents only when task-dependent. Put only stricter or orthogonal personal habits as sections of `repository-docs/personal.md`; personal rules never replace repository-owned policy and are never committed — the shared alternative is a repository-owned document. That exclusion is written per clone by `hooks/install-git-hygiene` into `.git/info/exclude`, not into a tracked `.gitignore`, and it hides only an untracked copy. Stop for any conflict.

The selected Todo backend is the mandatory first record only after a request passes the Skill's applicability gate: a repository development request or an explicit `$taskflow` invocation. Local mode uses `TaskFlowDocs/todo.md`; remote mode uses the selected configured GitHub or GitLab Issue repository and keeps a minimal local task reference only after promotion. Read-only explanation, translation, status, research, review, and diagnosis do not create Todo or task documents. Each qualifying batch import creates or updates one Todo item per source requirement, retaining source plus external identifier/link when available; the batch itself is metadata only. Todo retains triage metadata and a task link after promotion; PRD, Spec, Plan, and verification remain authoritative in that task directory.

A **live** entry carries every field `hooks/task intake` writes. A **closed** entry — one whose status is `done`, rewritten by `hooks/archive` at the moment of archiving — keeps only `- ID:`, `- Status:`, `- Goal:`, `- Task:` and `- Next action:`. The rest are intake facts nothing reads once the work is finished, and the free-form prose under them is carried verbatim into the achieved `plan.md` under `## Todo Record` before it is removed, because that prose is the analysis behind the task and is not duplicated by the Plan. `Goal` stays for two reasons: the heading is a byte-truncated copy of it, and `hooks/task`'s duplicate-goal check reads the field on every entry regardless of status. `Updated` is the one field a later `hooks/reopen` has to insert, since a closed entry no longer carries it.

Each index entry records document class, repository-relative source path, applicable phases, existence, and status. The personal-rule row is the one exception to `existence`: it names a routing location and reads `Exists: local`, because the file it names is never committed while the index is, so a per-clone answer there would leave the committed file permanently modified on the clones that have one. That index contains routing metadata only; repository-owned documents remain authoritative at conventional source locations. When authorized to create a missing document, reuse an established conventional filename or use `README.md`, `CONTRIBUTING.md`, `CODE_STYLE.md`, or `ROADMAP.md` for those classes. Never copy or symbolically link repository-owned documents into `repository-docs/`, which contains `index.md` plus optional local personal rules in `personal.md` (never committed).

When a user changes an approved task fact, classify it before editing artifacts. The classification (work revision vs Task-version material change) and the required action for each are defined in `SKILL.md` under User-change trigger; this reference does not restate them. Never update only one core document after a material user change.

## Repository Rule Intake

Run `repo-rules preflight --root <target-project>` after identifying a development project and before selecting a branch or drafting a Plan. Both a declared subproject and its Git root can supply a rule. There is no inheritance across separate Git repositories. The preflight prints the available policies and how to open missing default templates. Show the templates and obtain the user's decision before drafting substantive work. A selected default is satisfied once the approved document exists at its source path.

If conventional rule files are still missing when running `task approve`, add one section to `plan.md`. Keep the heading, field names and values outside fenced examples. Use a repository-relative file path for each alternative and describe the confirmed decision.

```markdown
## Repository Rule Intake

- Scope: development
- CONTRIBUTING.md: alternative | .github/CONTRIBUTING.md | The user confirmed the existing contribution policy.
- CODE_STYLE.md: deferred | The user agreed to use the project's formatter for this task and decide shared style later.
```

A task that does not change code, tests, build or CI can record `- Scope: non-development | <reason>`. A complete set of rule files requires no section. New approval of a previously drafted Plan uses the same checks. An already approved Plan continues under its current approval.

## Artifact language

Write `prd.md`, `spec.md`, `plan.md`, and `reference/` prose in the user's working language, including every section heading the list below does not name.

The rule binds the document, not whoever drafts it: prose that arrives from a capability and is folded in obeys it exactly as prose you write yourself does. A capability supplies a shape to fill, and the language of its template is not a policy adopted along with it.

Hooks parse task documents by exact text, so the lines they match stay English verbatim:

- Section headings a hook matches by name: `## Approval`, `## Skills / Tools Used`, `## Capability Contributions`, `## Verification / Review`, `## Change Log`, `## Items`, `## Removed`, `## Active / Resumable`, `## Closed / Reference Only`, `## Reference Pointers`, `## External Facts`, `## Related Todos`
- The two answers inside `## External Facts`, which `hooks/task approve` reads at column 0: `- Depends on external facts: no` with a following `- Why not: <reason>`, or `- Depends on external facts: yes` with at least one `- Source: <absolute http(s) URL>` and one `- What it settled: <conclusion>` per source. The field names and the two words `no` / `yes` are read literally; the reasons and conclusions are prose and follow the user's language. Two further checks ride on them: a `no`'s reason must contain a backticked path or a `path:line`, so the reason points at where the conclusion is settled rather than describing it in the abstract; and a `yes`'s every `- Source:` must be backed by a matching line in `<absolute-git-dir>/taskflow/external`. That file has two writers and one row shape each: `hooks/external-evidence` appends one absolute URL per line, taken from any tool event whose text carries one — no tool name is consulted, so MCP, built-in search, and a CLI run through `Bash` all count — while `bash hooks/task external <url> --why '<conclusion>'` appends `declared|<url> — <why>` for a source earned with no observable tool event (the user supplied it, the host wires no tool event). `approve` accepts both and reports the declared ones separately, because a declaration is not an observation. That store and `taskflow/evidence` are separate on purpose — `evidence` releases a stage and only `Skill`/`Agent`/`mcp__*` may enter it, while `external` releases nothing and exists so a lookup can be told apart from a lookup that never happened.
- The reinforce bullet inside `## Reference Pointers`: `- [Reinforce] \`<path>\` — <reason>`, matched at column 0. The marker, the backticks and the `—` separator are text a hook reads; translating or re-indenting any of them turns the declaration off without an error. The reason after the separator is prose and follows the user's language.
- The `## Todo Record` heading: not matched by any hook, but it is written by `hooks/archive` and must stay at column 0 in `plan.md` — the same rule that keeps it out of a Todo entry, where a column-0 `## ` line is a section boundary to every hook that splits the file.
- Entry headings a hook matches by name: `### Step N — <name>`, `### SN — <Agent>`
- The `## Related Todos` field `- Primary Todo accepted: yes` (or `no` while pending) is read by the completion gate.
- The `## Approval` fields, in order: `- Status:`, `- Approved by:`, `- Approved at:`, `- Approved version:`, `- Approved scope:`
- Todo field names: `- ID:`, `- Goal:`, `- Task:`, `- Source:`, `- Status:`, `- Updated:`, `- Next action:`
- Blockquote and inline lines: `> Task version:`, `> Status:`, `> Current Task version:`, the `- Status:` lines inside Steps, session entries, and Todo entries, and the `- [ ]` / `- [x]` checklist markers.

The list is the whole boundary. A heading outside it is prose and follows the user's language; translating one is safe because the hooks read the `## ` prefix as the section boundary and never the words after it. A skeleton arrives in English whatever the language — `hooks/task promote` writes one into every new document, and a capability invoked for a phase brings its own — and a skeleton is not prose this rule governs: an unedited scaffold heading may stay in the language it arrived in, and it follows the rule once you edit it. That exemption ends at the headings. The prose written underneath them is not the skeleton's and not the template's: it is yours, and it is in the user's working language however the words around it are phrased.

Field *values* written by a hook are fixed English tokens (`approved`, `done`, `in_progress`) and are not translated; prose inside a value you write yourself may be in either language.

This applies to documents created from now on. Existing documents are not rewritten for language, in particular not under `TaskFlowDocs/achieved/`, which is read-only history.

## Required content and extensions

The outlines below are a minimum, not a maximum or a requirement to discard another capability's useful material. Add relevant sections, examples, tables and evidence to the current authoritative documents. Keep machine-read headings and fields unambiguous; fenced examples are illustrative, not live approvals or task steps. Do not use an unclosed fence or duplicate a reserved section.

Choose detail by the task's complexity and risk. A small change can be brief when its goal and verification are clear. For a cross-layer change, retain enough information about responsibilities, contracts, edge cases, decisions and verification to let someone implement and review it without guessing. A short summary is not a substitute for the supporting detail a tool actually established. Review whether each requirement is actionable and each acceptance criterion has verifiable coverage; neither a word count nor a complete list of headings proves quality.
## Minimal layout

```text
TaskFlowDocs/
└── YYYY-MM-DD-short-slug/
    ├── prd.md
    ├── spec.md       # large tasks only
    ├── plan.md
    ├── sessions.md   # optional
    ├── reference/    # optional
    │   └── index.md  # optional when materials are numerous
    └── old/          # optional, superseded versions only
```

## PRD outline

```markdown
# <Task title>
> Task version: v1
> Status: planning

## Goal
## Task Kind
## Background / Confirmed Facts
## Requirements
## Acceptance Criteria
## External Facts
## In Scope
## Out of Scope
## Risks / Deferred Items
## Open Questions
```

**`## Task Kind` is written by `hooks/task promote`, not by the author.** It carries `- Kind: defect`, `capability`, or `internal`, and it is what decides whether `hooks/task approve` also asks that the `[PRD]` line name something that investigates a cause. Its position above every section it governs is deliberate: a defect's `## Background` says what was observed, and that is only meaningful once the document has said the request was a defect in the first place.

It is a declaration, not an inference. A PRD with no `## Task Kind` is not refused — it was written before the field existed, and refusing it would rewrite history to fit an implementation — and neither is one that says `capability`, because only an explicit `defect` opts a task into the stricter check.

**What the check can and cannot tell.** It can tell that a defect task named a capability of the investigating kind, or that it recorded the absence deliberately through `task unaided PRD --considered 'root cause investigation'`. It cannot tell whether that capability was any good, or whether its findings were right — a name matching the vocabulary passes. That ceiling is stated rather than papered over: closing it would mean writing an investigation method into TaskFlow, and the workflow's own boundary says that method belongs to the capability it came from.

## Spec outline for large tasks

```markdown
# Spec — <Task title>
> Task version: v1

## Objective and Success Criteria
## Architecture Boundaries and Responsibilities
## Project Structure / Affected Files
## Interfaces, Data Flow, and Contracts
## Invariants and Compatibility
## Validation and Error Semantics
## Code and Test Constraints
## Design Decisions and Alternatives
## Open Questions
```

**Two of those sections carry the task's model of the system, and they are what make a coarse requirement tractable.** Without them an Agent can only see where a symptom appears, not where it is caused — and a requirement stated at the level of "this behaviour is wrong" has no filename attached to it.

`## Architecture Boundaries and Responsibilities` must answer, for every layer the change touches:

- what that layer is responsible for;
- **what it is explicitly not responsible for** — the section that stops a fix from landing one layer away from its cause;
- which direction the dependencies run, so a change's blast radius is visible before it is made.

`## Interfaces, Data Flow, and Contracts` must give, for every boundary the change touches, the input and output contract in both directions: what the producing layer guarantees, and what the consuming layer is therefore entitled to assume. A contract written this way is also what makes an intermediate value checkable — a downstream layer that only reads a value it was promised cannot tell whether the value is right, but a reader of the contract can.

Do not restate the directory layout in these sections. `## Project Structure / Affected Files` already lists paths; the architecture sections exist to say what the paths mean, not where they are.

## Declared repository rule checks

A repository can declare structured checks in its authoritative
`CONTRIBUTING.md`. Use a single `## TaskFlow required checks` section for
lines like `- host-coverage: claude-code, codex, codebuddy, dsh, trae`.
Rule and target IDs use lowercase letters, digits and hyphens. Explain each
rule's scope in the contribution guidance. A repository without declarations
follows its existing approval and completion flow.

In the Plan's `## Repository Rule Checks`, record the applicability of every
declared rule and how the task will verify each target. For example:

```markdown
## Repository Rule Checks

- host-coverage: applies
- host-coverage/codex: Step 2 | Exercise the prompt with the candidate hooks and save the host result.
```

An unaffected rule uses `- <rule-id>: not-applicable | <reason>`. Explain the
task-specific boundary. An applicable rule needs all its declared targets and
exactly one existing numbered Step for each verification entry.

Under `## Verification / Review`, add `- <rule-id>/<target>: verified | reference/<file>.md`
for a measured result. In that evidence file, add a section named
`## <rule-id>/<target>` with an `- Evidence: <actual result and its basis>`
line. For a documented limitation, use `unsupported` and record
`- Limitation:`, `- Source:` and `- Alternative:` in that target's section.
Separate simulated cases from real host observation in the evidence.
Unverified results leave the check open.

Approval records a fingerprint of the declared targets, applicability and
planned verification. Before completion or direct archive, TaskFlow checks that
the approved obligations still match and every applicable target has evidence.
If the requirements change, follow the task's version and approval workflow.

## Plan outline

```markdown
# Plan — <Task title>
> Task version: v1
> Status: planning

## Spec Pointers
## Reference Pointers
## Related Tasks
## Skills / Tools Used
- [PRD] `<name>` — purpose: `<why it was invoked>`; outcome: `succeeded | failed | unavailable`; incorporated: `<reviewed conclusion or None>`
- [PRD] `Unaided — no capability applied to this phase; considered: <concept classes inspected>`
- [Test] `<name>` — purpose: `<why it was invoked>`; outcome: `succeeded | failed | unavailable`; incorporated: `<reviewed conclusion or None>`
- [Test] `Unaided — no capability applied to this phase; considered: testing strategy`
## Preconditions
- [ ] Applicable repository documents and personal rules inspected; precedence/conflicts recorded.
- [ ] For remote/fork/PR work: remotes, target repository, base branch, local branch/base, freshness limits, and required checks recorded.
- [ ] For PR creation/update: applicable template path, every required-field mapping, and template verification recorded.
- [ ] Missing governance drafts and explicit approvals recorded before they become binding.
## Plan Review
- Verdict: sound | needs revision
- Coverage: <which Step covers each acceptance criterion in `prd.md`, and any that none does>
- Verifiability: <whether each Step's Verification can actually verify its Acceptance>
- Layer ownership: <whether any Step makes a later check go green by editing what it reads>
## Approval
## Steps
### Step N — <name>
- Goal:
- Dependencies:
- Files:
- Implementation checklist:
  - [ ] <implementation item>
  - [ ] <documentation / test / review item>
- Acceptance:
- Verification:
- Rollback:
- Status: pending | in_progress | done | blocked
## Checkpoints
## Verification / Review
## Change Log
- <YYYY-MM-DD> <work revision or Task version> — <one-line reason>; affects <files>
## Follow-ups
## Version History
```

`plan.md`'s `## Change Log` records work revisions — wording or approach changes, progress, results, and other updates that do not alter an approved contract. Append one line per revision and keep the current Task version. Only a Task-version material change bumps `vN`, updates every core document atomically, and returns to approval; never treat a wording or approach clarification as a Task-version event.

`## Plan Review` is the Plan read before it is approved, and `task approve` refuses a section that is absent, empty, or answers fewer than all four lines. **The `Verdict` line is what makes it a review rather than a checklist**: `sound` lets the approval through, `needs revision` refuses it, and anything else is refused as unreadable.

The four lines record the *result*; how the result is reached is stated once, in `SKILL.md`'s Phase 4, as three ordered passes: coverage criterion by criterion, then each Step's Verification against its own Acceptance, then the intended edits read for what they touch. This file does not repeat that procedure, for the reason a second copy of any rule is a second thing to drift — and the fields here have to stay recognisable as that procedure's output, which is why each line names what a pass produces rather than a summary of it.

**A finding changes the Plan before it changes the verdict.** Revise, then review again from the start, because the Plan being approved is the one that now stands. `needs revision` is reserved for what the reviewer may not decide alone — a finding that overturns an approved requirement, or needs the user's choice — and because that verdict stops the approval, it means "I will not ask for approval until this is settled", never "I will fix it next". The distinction is what keeps the section from becoming a place to file objections beside a document that is approved regardless.

The vocabulary is two words because the command cannot weigh an argument: a scale it cannot read is a number it would ignore, and two words are the ones its behaviour differs on. What it still cannot judge is whether the verdict is *right* — a reviewer who answers `sound` over a Plan that does not solve the problem gets the approval it asked for. That gap is the reviewer's, and naming it here is the honest ending: what the gate buys is that the question is unavoidable and the answer has a consequence, not that the answer is correct.

It lives in the Plan rather than in a file of its own because this repository admits one fact source per task, and because a review stored away from the document it judges is a review the approver has to go and find.

`## Plan Review` sits above `## Approval` because that is where the reader looks before saying yes, and because `task approve` reads the Plan once and refuses before writing any Approval field. Move it below and the section is still found, but the document then asks for approval before it reports what was checked.

List a capability only after an actual invocation attempt. Discovery or selection is not use. A failed or unavailable optional invocation may be recorded when relevant, but it has no incorporated conclusion and does not block the base flow unless it is required for correctness. The phase-to-concept table in `SKILL.md` says what class to look for; this rule says what may be recorded afterwards.

`## Skills / Tools Used` is required, not optional, and reports actual stage-tagged invocations, declarations or unaided decisions. Observed calls are bound to the task, version, stage and session selected before the call. For Test, use `capability-context release-test` to release a matching observed call; `task unaided Test` records an unaided decision. Unbound legacy evidence cannot release a new stage. See `SKILL.md` for commands. An unaided example is `Unaided — no capability applied to this phase; considered: <concept class>`.

For a version transition with an inheritance baseline, keep the exact `## Version Inheritance` heading and the disposition fields defined in [Versioning and recovery](versioning-and-recovery.md). Use current headings for retained and revised destinations.

`task approve` requires `[PRD]`, `[Plan]`, and `[Test]`, plus `[Spec]` when present. It reconciles each line against that stage’s release or explicit declaration. An unaided line must carry the declared concept class. A mismatched or missing record blocks approval; a store whose releases outrun its evidence is also refused. Fold reviewed capability output into the appropriate task artifact.

For an observed or declared stage capability, write one line for its effective choice under `## Capability Contributions`. Give the exact name, a current task artifact and heading, and the change the capability helped make.

```markdown
## Capability Contributions

- [PRD] `example:requirements` | prd.md#Acceptance Criteria | Require readers to reproduce a decision using only the recorded input.
```

The PRD entry points into `prd.md`, the Spec entry into `spec.md`, and the Plan entry into `plan.md`. Test may point to the test design in the Plan or Spec. Put auxiliary lookups in facts or references, and test execution receipts in verification. Approval checks the active choice and the presence of a unique current section with content. The Agent checks that the contribution actually changed a requirement, design decision, executable step or test design. Unaided uses its recorded concept class and needs no tool contribution.

`## Reference Pointers` lists what this task's work is read against. A plain bullet there is material already consulted; the line below is a declaration that it must come back while the task runs:

```markdown
- [Reinforce] `<repository-relative path>` — <why this task cannot do without it>
```

`hooks/prompt-reminder` prints those paths once per prompt, between the in-flight task line and the classification question, and prints nothing for a Plan that declares none. The list follows Plan order and a pointer declared twice prints once. The marker, a backticked path, the `—` separator, and a non-empty reason after it are all required; a line missing any of them is dropped rather than read as far as it parses, because a malformed entry reported as a pointer is worse than an ignored one — it claims a document is missing when what is actually wrong is the bullet. The bullet has to start at column 0: an indented one is not matched, so keep it flush left under the heading.

The path has to be a POSIX repository-relative one. A leading `/` or `~`, a backslash, a colon, and any `..` segment each name something the hook cannot resolve — an absolute path, a Windows drive or UNC share, a URL scheme, or a directory outside the worktree — so each is dropped rather than printed. A fenced block is skipped, which matters because this file's own Plan outline is fenced and contains the heading: pasting the outline before filling it in declares nothing.

**Who marks it, and by what test.** The Agent writing the Plan marks it; the user reviews the list when approving that Plan. Both questions are settled here because nothing else can settle them: the hook cannot read a document and decide whether it matters, and a second judge would be a second standard. An entry earns the marker when all three hold, each answerable while the Plan is being written rather than guessed at:

1. **It spans Steps.** Something one Step alone consults belongs in that Step, not in a list printed every prompt.
2. **Violating it is silent.** Nothing turns red when it is ignored — no assertion, no lint, no review checklist item.
3. **No code states it.** A rule the suite already enforces needs no reminder; the failure is already loud.

The second is the one that does the work. Mark what breaks quietly and forgets itself; do not mark `CODE_STYLE.md`, because a violation there is caught, or a rule `hooks/smoke-test` asserts, because the reminder would duplicate a louder signal.

**When the material goes wrong.** A path that no longer resolves prints as `MISSING: <path>` in the same line rather than disappearing — material vanishing is exactly what this list exists to surface. A pointer whose content contradicts the implementation is a work revision: fix the affected documents and add one change-log line, keeping the Task version. Only if the material overturns an approved requirement does it become a Task-version material change, per the User-change trigger in `SKILL.md`. Whether a *repository* document is wrong is a separate deliverable, not something this list judges.

## Research, decision and experiment plans

Discuss the profile when an admitted TaskFlow task delivers research, a decision or an experiment. Mark the PRD with `## Planning Profile` and one `- Type: research`, `- Type: decision`, or `- Type: experiment`. Work through the plans below with suitable tools or unaided. Use the same criteria for judging the plan in either case. The headings, types, and field names in this section are parsed in English. Write their values in the user's working language, keeping the literal `pending`, `Step N`, and `none` where used.

### Built-in drafting method

1. **PRD.** Identify who will make which decision and what evidence could change it. If the direction is open, compare the status quo and one or more plausible alternatives. For each, write an assumption, a counterexample that could disqualify it, and the cheapest check that would distinguish it. Carry the chosen question, scope, constraints, and observable acceptance into the PRD. Record open questions and their effect on the decision.
2. **Evidence and design.** Separate known facts from evidence still to collect. For each material claim identify the source or collection step. Define the unit of comparison, exclusions, and what counts as comparable. State the decision rule before collecting outcomes, including when to retain the baseline or defer the decision. For a large task put the comparison protocol and error handling in the Spec. For a small task carry these directly into the Plan. For experiments, freeze the inputs and define the baseline, scoring, and stop or rerun conditions before reading results.
3. **Plan.** Turn each evidence gap or design decision into an action with an input, a task-relative deliverable, and an observable condition for the next step. Put a cheap check for the most consequential unknown first. Cover the route from evidence collection through the decision or handoff. A runnable first step should explain where to get its input, what to do with it, and when to stop if it is missing or unusable.
4. **Review.** Walk through the Plan from the task documents alone. Trace the first step to an input, then trace a plausible success and failure to their next actions. Trace the final decision back to the acceptance criteria. Put concrete results in `## Plan Review`. A listed source with no retrieval instructions, an undefined comparison, or a Step that just says “research and decide” needs revision before a sound verdict.

In a team selection study, the PRD could define independence as preserving all required inputs on the first attempt and state that missing permission evidence blocks a recommendation. The Spec could freeze the same goal and manifest for each candidate and define how manual corrections are flagged. The Plan turns those decisions into two executable steps:

```markdown
## Planning Method

- Question: Which candidate team can begin independently with the recorded input and permissions?
- Evidence: pending | Step 1 | Collect two pre-dispatch manifests and their permission and attachment records.
- Eligibility: Compare teams that received the same goal and can retrieve the same inputs. Exclude demos with manual corrections before the first dispatch.
- Decision rule: Prefer a team only if it passes all three independent trials and its first dispatch preserves every required input and permission. Keep the baseline on a tie or missing evidence.
- Method: Compare independent routing, team composition and permission failures separately. Record which tested assumption changes the shortlist.
- Unknowns: pending | Step 1 | Missing attachment records prevent an independence conclusion. Verify their availability in the manifest audit.

## Steps

### Step 1 — Compare pre-dispatch manifests

- Start from the task's candidate list. Retrieve the first pre-dispatch receipt for each candidate. Compare goal, permissions, and attachment identifiers with the approved input manifest. Mark missing records and candidates that received a manual correction.
- Deliverable: `reference/manifest-audit.md` with one row per candidate, its received inputs and permissions, and each exclusion with its reason.
- Next condition: Start candidate trials only if the pairs are comparable. Pause the affected trial if a required record is missing.

### Step 2 — Run and score independent trials

- Use the comparable candidates from Step 1 and send the frozen manifest three times per candidate. Read the first attempt before inspecting any repair. Score input, permission, and attachment checks separately.
- Deliverable: `reference/trial-verdict.md` with per-attempt results, receipt links, exclusions, and the decision under the predeclared rule.
- Next condition: Recommend a candidate only when all three trials pass. Keep the baseline for tied or incomplete results and list the missing evidence needed for another comparison.
```

Add `Baseline`, `Data freeze`, `Scoring` and `Stop or rerun` to the experiment's `## Planning Method`. Keep the same structured fields if a tool supplies a result. In `Method`, say what changed because of that result, or document the concrete method followed unaided. For `Evidence`, use a nonempty Markdown file under `reference/`, a public URL, or `pending | Step N | evidence to collect`. Use `none` for evaluated unknowns when there are none, or `pending | Step N | impact and verification`. Record facts the PRD already relies on under `## External Facts`. Keep unanswered questions open until the planned evidence step can settle them. Every numbered Step under `## Steps` states its `Deliverable` and `Next condition` along with the ordinary execution fields. `task approve` checks these fields for marked tasks. Review the evidence and decision rule before requesting approval.

## Release task documents

A release does not use task documents at all. It runs `RELEASE.md` directly, on the base checkout, with no Todo item, no task directory, no branch, and no PRD, Spec, or Plan — so there is nothing here to restate a procedure or to drift from one. The record of a release is its `CHANGELOG.md` section and its GitHub Release body; `RELEASE.md` names what they carry, and this reference does not repeat it.

The approval a Plan's `## Approval` block normally records comes with the procedure instead: the release owner approves the release commit before `RELEASE.md`'s step 5 pushes. A release that also changes the plugin is ordinary development work and takes the full path above; only shipping what is already merged is the exception.

## Output routing

| Generic output | Task destination |
|---|---|
| requirements / PRD | `prd.md` |
| design / specification | `spec.md` when required |
| plan / task list / checkpoint / review | `plan.md` |
| applicable development request / explicit `$taskflow` request | selected local Todo or remote Issue before task selection |
| research / evidence | `reference/` |
| resume index | `sessions.md` |

If there is no research, do not create `reference/`. If `reference/` is small, `index.md` is optional. If a tool emits a default root-level artifact, move or rewrite its content into the current task destination before accepting it as authoritative. Rewriting it covers the language as well as the structure: what folds in is the shape, and the prose is rewritten in the user's working language rather than carried over from whoever produced the draft.

A new Task version or a user change is governed by the lifecycle rules in `SKILL.md` (User-change trigger, Phase 5 Build, Complete and archive); this reference does not restate them. Archive a completed task as one transaction per `SKILL.md`. Tool output is candidate material until the core-document owner reviews and merges it.

When a Skill or tool is used, add one concise entry to `plan.md` with its name, purpose, and incorporated conclusion. Do not record checks that led to no tool use. Tool output is candidate material until the core-document owner reviews and merges it.

## Related tasks

For a recurring research parent, record each child on a `- Children: TaskFlowDocs/<child-task>/` line. In the child's Plan record `- Parent: TaskFlowDocs/<parent-task>/ (Task version: vN)` under the same heading. Use `bash <hooks>/task-children <parent-todo>` for a read-only view of the children's current phase, version, checkpoints and gaps. If several worktrees contain the same child, select its actual checkout with `--child-root <child-task> <checkout>`. The parent owner decides when the combined evidence satisfies the parent goal.

Put lightweight dependency links in `plan.md`:

```markdown
## Related Tasks
- Parent: `<task path> (Task version: vN) or None`
- Children: `<task path or None>`
- Depends on: `<task path or None>`
- Blocks: `<task path or None>`
- Related: `<task path or None>`
```

`Parent` and `Children` carry direction; `Related` is symmetric and covers tasks with neither. `Parent` names the Task version the link was planned against, because that is the version the relationship was reasoned from — the coordination rules that use it are in `SKILL.md` (Existing-task-first selection). Do not create a global task index solely for these links.

## Research evidence in planning

Propose this workflow when research or data analysis informs a material decision in a TaskFlow task. The selected task declares the workflow in its PRD.

```markdown
## Research Evidence

- Mode: required
```

Record one entry per reviewed finding in `reference/evidence.md`. Keep the reference to a public source, tracked repository material, or shareable output. Adopt useful findings from external or local tools after review. Keep raw private data at its existing location and use a shareable result or a redacted reference.

```markdown
## E-01

- Source: the public URL, repository file and revision, or shared result
- Finding: the claim the source supports
- Verify: the section, command, or method a reader can use to check it
- Limitation: the evidence boundary that matters to the decision
```

In each of the PRD, Spec, and Plan, add one `## Evidence Use` section. One entry can inform different decisions across documents. Link its ID with `- E-01: <the decision or step it informs>`. In the PRD explain its effect on a question or acceptance criterion. In the Spec explain its effect on a method, design, or limitation. In the Plan explain its effect on the execution sequence, a verification step, or a stop condition. If the existing small-task route omits a Spec, record the usual reason under Plan's `## Spec Pointers` and explain the design decision in the Plan.

If an answer depends on evidence that has not arrived, use a group of three lines in that document's Evidence Use section.

```markdown
- Unknown: which observation remains unresolved
- Impact: which decision is constrained by this gap
- Verify: how and when to close it
```

At least one supported decision or complete Unknown group belongs in each applicable document. An index is required when a document cites an evidence ID. In a marked task, `bash <hooks>/research-evidence <task-directory>` checks the evidence structure used by approval and final completion. Keep the cited material available through archive. Review each underlying source, its limitations, and the decision it informs before approval. Keep the existing `External Facts` and `Skills / Tools Used` records for external lookups and stage activity.

For a marked research plan, give each critical acceptance criterion a stable ID in the PRD. Match each ID to the actual deliverable and the check it must pass in the Plan. Use this requirement with a stage capability or with Unaided work.

```markdown
## Research Acceptance

- R1: A reviewer can recover each required field from the recorded source.
- R2: Record availability of the optional timing field.
```

```markdown
## Research Delivery

- R1 | required | reference/results.md | Trace each required field to a sample record.
- R2 | allow-unknown | reference/results.md | Record timing coverage and any remaining uncertainty.

## Research Delivery Review

- R1 | verified | reference/verification.md | Traced the required fields in the reviewed samples.
- R2 | unknown | reference/verification.md | Timing cannot be compared for the missing source. | Recheck when the timestamped receipt is available.
```

Approval records the accepted criteria, delivery paths, verification methods and unknown policy. Write the review after opening the actual deliverable and checking a small sample against the source. Record which fields you could locate and classify, and how gaps affect the result. Completion checks the approved criteria against the current ones, verifies that each has a review, and confirms that the referenced local files exist. For an unknown, the approved delivery must allow it, with the impact and next verification recorded separately.

## Reference index when needed

When `reference/` is large enough to need navigation, add `reference/index.md` and list each item with:

```markdown
- Status: candidate | verified | rejected | superseded | archived
- Source: URL, DOI, code path, or experiment identifier
- Collected: YYYY-MM-DD
- Conclusion: what this source supports or contradicts
- Used by: PRD / Spec / Plan section
- Integrity: file hash or access date when useful
```

Do not alter external source files to add status metadata. Update the index or a team-authored note. When `reference/evidence.md` exists, link to it from the navigation index.

## Session outline

`TaskFlowDocs/<task>/sessions.md` is the resume index. Whether an entry must exist is a condition rather than a judgement — a session that ends while its task is not `completed` writes one — and `SKILL.md` under **Sessions and collaboration** states that condition and the fields to record; this reference does not restate it. Hook and Agent own different fields: the SessionStart hook writes the session id, agent, availability, started/last-active timestamps, code working directory, task artifact directory, and Task version/phase; the Agent owns `Last completed`, `Next step`, and `Notes`, and is the only writer that may mark an entry `closed`. The file stays out of Git — machine-local resume data, excluded by `hooks/install-git-hygiene` in the clone's own `.git/info/exclude` — and a copy committed before that rule existed stays tracked and visible rather than being hidden. Never restate progress or next-step detail here that belongs in `plan.md`.

```markdown
# Sessions — <Task title>
> Current Task version: v1

## Active / Resumable
### S1 — <Agent>
- Status: resumable | closed | unavailable
- Primary: yes | no
- Session availability: local-only | account-scoped | shared | expired
- Session ID:
- Started:            # hook-owned
- Last active:        # hook-owned
- Code working directory:
- Task artifact directory:
- Task version / phase:
- Last completed:     # Agent-owned
- Next step:          # Agent-owned
- Resume:
- Notes:              # Agent-owned

## Closed / Reference Only
```

Record a platform's actual resume command only; do not assume one Agent's session ID or command works in another Agent.
