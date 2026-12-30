# Changelog

## [Unreleased]

## [1.3.17] ? 2026-12-30

### Changed

- Keep concise, readable task version transitions in the current Plan instead of creating a separate version record for each transition.
- Recover prior task documents from Git when available, or from archived copies when necessary; preserve existing archives and approval safeguards.

### Installation

- Update pinned marketplace references to `v1.3.17`. Copilot uses the standalone plugin from the release tag; Gemini uses the platform-specific release assets.

### Verification

- The [merged main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/52656346379) passed Ubuntu, macOS and Windows; its release consistency result was reused under the existing verified-input rule.
- Task transition fixtures and host packaging paths were checked. Interactive sessions on the seven supported hosts were not run. Git-only snapshots may become unavailable if their history is rewritten.
- The release diff consists of version metadata, installation references, this changelog and the generated Copilot runtime.

## [1.3.16] — 2026-12-27

### Fixed

- Restore Codex hook discovery by moving the Copilot Agent Plugins manifest out of the repository root.
- Avoid a false failure in the prompt-reminder smoke test when its output pipe closes early.

### Changed

- Reuse successful PR test steps on main only when the tested Git tree and workflow match.
- Reuse release consistency checks only when the release job also recorded matching Git tag and branch inputs. Missing evidence, changed refs, and legacy history-dependent pins trigger a fresh check.

### Installation

- Copilot installs the standalone plugin from the selected release tag. Update pinned marketplaces to the new tag; the install ID stays `taskflow@taskflow`.
- Gemini still installs from the platform-specific release assets. Existing tags are unchanged.

### Verification

- The [merged main Hooks run](https://github.com/hkwuks/TaskFlow/actions/runs/52129007215) passed the non-macOS jobs. The [completed PR macOS smoke job](https://github.com/hkwuks/TaskFlow/actions/runs/52128916239/job/161191007068) tested an identical Git tree and supplies the macOS result.
- An isolated Codex 0.170.0 test found 13 TaskFlow hooks after the fix, up from 0. Copilot CLI 1.0.129 installed the skill from the dedicated package; the packaged Windows SessionStart command was also tested separately. An online model session was not tested.
- The release commit contains version metadata, install examples, this changelog, and generated Copilot runtime trees identical to the shared hooks and skills.

## [1.3.15] ? 2026-12-25

### Changed

- Report the previous and current worktree names and paths when a worktree is reused.
- Allow trusted CI reuse for qualifying archived-task follow-ups while retaining job and workflow checks.
- Align the Copilot plugin manifest and hooks with Agent Plugins and move detailed guidance into a referenced document to meet the Skill line limit.

### Installation

- Marketplace catalogs and pinned installation examples use the single `v1.3.15` tag. Copilot catalog review remains separate from this release.

### Verification

- The [merged main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51729930419) is the release base validation; the [PR workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51728738475) passed on Ubuntu, macOS and Windows.
- Seven-host synthetic event replay and an isolated Copilot CLI installation passed; live interactive hook execution remains unverified.
- This release commit changes version metadata, installation examples, marketplace references and this changelog only.

## [1.3.14] — 2026-12-24

### Added

- Add synthetic gate and diagnostic replay coverage for seven supported agents, with CI checks for host configuration.
- Record Gemini session, prompt and tool events in opt-in redacted diagnostics.

### Installation

- Marketplace catalogs and pinned installation examples use the single `v1.3.14` tag.

### Verification

- The [PR Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51562775679) passed on Ubuntu, macOS and Windows; the [merged main workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51572765040) provides the base validation.
- Synthetic replay does not replace interactive testing in each live agent host.
- This release commit changes version metadata, installation examples, marketplace references and this changelog only.

## [1.3.13] — 2026-12-23

### Changed

- Package Gemini CLI as a dedicated extension with host-specific hooks and a release asset.
- Update Gemini CLI and GitHub Copilot installation guidance, and prepare catalog integration for supported agents.

### Installation

- Marketplace catalogs and pinned installation examples use the single `v1.3.13` tag.

### Verification

- Base validation: [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51365678002). The preceding [PR workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51356855713) passed Ubuntu and Windows; macOS was cancelled while waiting for a runner. The prior commit passed the three-platform matrix before documentation-only changes.
- Host event fixtures and documentation checks do not replace live interactive verification for every agent. External catalog submissions and review remain separate from this release.
- This release commit changes version metadata, installation examples, marketplace references and this changelog only.

## [1.3.12] — 2026-12-23

### Added

- Support Gemini CLI and GitHub Copilot alongside the existing agent integrations.
- Carry an explicit release request into session- and project-scoped preparation for declared release files, without repeated per-edit authorization.

### Changed

- Require evidence of Codex Desktop before suggesting its worktree relocation flow.
- Reuse eligible verified CI results for main pushes, while preserving conservative checks.

### Installation

- Both marketplace catalogs and pinned commands use the single `v1.3.12` tag.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51116750472) passed Ubuntu and Windows; macOS was cancelled without an assigned runner. The [PR workflow](https://github.com/hkwuks/TaskFlow/actions/runs/51102392851) passed all three platforms against the identical Git tree `dd285bdfc0ab595a574ec2d5ae970903d382b565`.
- Seven-host adapter coverage uses synthetic events and documentation review; live user interaction has not been verified for every host. Release preparation relies on the agent faithfully carrying out the user request, not on independent proof against same-user processes.
- This release commit changes version metadata, installation examples, marketplace references and this changelog only.

### Release

- Tag `v1.3.12` selects the same release snapshot in both marketplace catalogs.

## [1.3.11] ? 2026-12-17

### Added

- Provide a timestamped environment snapshot at session start and refresh it when the local date or session working directory changes, without repeating it on every prompt.
- Wire the snapshot into Claude Code, Codex, CodeBuddy, dsh and Trae using their existing hook mechanisms.

### Installation

- Both marketplace catalogs and the pinned commands in the English and Chinese READMEs use the single `v1.3.11` tag.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/50020720016) passed on merge commit `c510f484da31b06ab34c8f4ca1076fc66bf362eb` across Ubuntu, macOS and Windows.
- Synthetic hook event and envelope checks cover five hosts; actual delivery to live host model sessions has not been verified. Trae event support and storage fallback limitations are documented in the archived task.
- This release commit changes version metadata, installation examples, marketplace references and this changelog only.

### Release

- Tag `v1.3.11` selects the same release snapshot in both marketplace catalogs.

## [1.3.10] — 2026-12-14

### Changed

- Reuse an eligible project worktree first. On Windows Codex Desktop, create and attach a worktree in the host location when necessary, then relocate it into the project and reattach it.
- Remove the Codex project Action fallback. Existing Action requests are reported and preserved for manual inspection.
- Guard relocation with ownership checks, a recovery journal, Git repair and verification before source cleanup.

### Installation

- Both marketplace catalogs and the pinned commands in the English and Chinese READMEs use the single `v1.3.10` tag.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/49314545238) passed on `ca5a7de9c623d565e45d4bc91d033504ac54dc2a` across Ubuntu, macOS and Windows; macOS passed on the second attempt after the first was cancelled while awaiting a runner.
- Real Windows cross-volume migration, Git repair, recovery and Codex chat attachment were tested. The other four host entry points were checked with fixtures, not live chats.
- Initialized submodules, symbolic links, hard links and alternate data streams stop relocation while preserving the source. External writers must be stopped; inherited ACLs follow the destination parent.
- This release commit changes version metadata, installation examples, marketplace references and this changelog only.

### Release

- Tag `v1.3.10` selects the same release snapshot in both marketplace catalogs.

## [1.3.9] — 2026-12-13

### Changed

- Tell users when TaskFlow reuses a worktree and identify its verified path and branch. New and continued workspaces are identified separately.
- Preserve the workspace origin for Codex Action status and retries. Existing records without an origin are reported as unknown.

### Installation

- Both marketplace catalogs and the pinned commands in the English and Chinese READMEs use the single `v1.3.9` tag.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/49089209736) passed on `61a032abaa0de32c275bb3f9c49c33a3d47ac084`, including Ubuntu, macOS, and Windows. The implementation and archived task are recorded in [PR #174](https://github.com/hkwuks/TaskFlow/pull/174).
- Git fixtures verified handoff, new worktrees, unknown origins, existing-task continuation, and Codex Action retries. Five host entry points were checked. Live chat display on each host and a native Codex Action menu click were not tested.
- This release commit changes version metadata, installation examples, marketplace references, and this changelog.

### Release

- Tag `v1.3.9` selects the same release snapshot in both marketplace catalogs.

## [1.3.8] — 2026-12-13

### Fixed

- Reuse successful CI jobs when an archive modifies only matching Todo entries and task documents. The Todo merge audit still runs.
- Update and validate the pinned installation commands in both READMEs during release preparation.
- Keep the Todo merge driver in the repository's common Git directory. Removing an old plugin cache leaves Git merges operational. A locked or read-only Git configuration produces a repair hint when an existing driver is unusable.
- Reject dirty initialized submodules when creating or checking a Git version checkpoint, including nested submodules hidden by Git ignore settings.

### Installation

- Both marketplace catalogs use the single `v1.3.8` tag. Both README files contain the matching version-pinned installation commands.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/49005364426) passed on `22aca91c7e9c6b16a7a65c98de831de9d2b517c7`, including Ubuntu, macOS, and Windows. The four fixes, task archives and PR verification are recorded in [PR #173](https://github.com/hkwuks/TaskFlow/pull/173).
- This release commit changes version metadata, installation examples, marketplace references, and this changelog. Release preparation was verified with both README files and both catalogs.

### Release

- Tag `v1.3.8` selects the same release snapshot in both marketplace catalogs.

## [1.3.7] — 2026-12-12

### Fixed

- Check available capabilities before drafting PRD, Spec, Plan, and Test artifacts. If no suitable capability is available, record the sources checked and the reason for using the Unaided path. [#171](https://github.com/hkwuks/TaskFlow/pull/171)
- Add `task contribution <stage>` to check the recorded capability, the current artifact section, and the actual contribution before requesting approval. Use the same checks for Claude Code, Codex, CodeBuddy, dsh, and Trae.
- Update the English and Chinese version-pinned installation examples to use this release's tag.

### Installation and migration

- Select the single `v1.3.7` tag to install this version. Existing draft records that identify only a capability category can be completed with the concrete candidate and outcome before approval. Previously approved stage records remain valid.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/48953333316) passed on `eaad00dce516b4ed78777b5cffcaebe7c9308567`, including the Ubuntu, macOS, and Windows smoke checks.
- Regression fixtures exercise the five Agent entry points, unaided decisions, and contribution validation. They replay synthetic host events.
- The release commit contains version metadata, installation examples, marketplace references, and this changelog. Local checks cover repository state, release metadata, the Skill, and whitespace.

### Release

- Tag `v1.3.7` selects the same release snapshot in both marketplace catalogs.

## [1.3.6] — 2026-12-12

### Fixed

- Use the direct TaskFlow worktree entry in Codex when the current chat permits the project path. Keep the user-triggered project Action available where supported. [#172](https://github.com/hkwuks/TaskFlow/pull/172)
- Apply the same directory rules to direct creation and Action preparation. Save the chosen directory in the request so execution, retries, and status use the same location, including for projects that already use `.worktree` or an explicit workspace directory.

### Installation and known limitations

- Select `v1.3.6` for a version-pinned install. Both marketplace catalogs use this single tag.
- Prepare pending Action requests again after upgrading so they record the target directory. Existing Git worktrees remain available for verified continuation.
- End-to-end testing of the configured Action from the Codex native menu remains open as `TF-20261211-9b4151`.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/48944611453) passed on `578c7d3f4ea595419dc95333005b6e22400a5b4c`, including Ubuntu, macOS, and Windows smoke tests. The Windows integration tests exercised the default, singular, and explicit workspace directories, request retries, and legacy requests.
- A separate local Windows smoke run stopped after its checkout became unavailable. The GitHub Actions Windows smoke checks passed.
- This release commit contains only version metadata, installation examples, marketplace references, and this changelog. Local release checks cover repository state, metadata, the Skill, and whitespace.

### Release

- Tag `v1.3.6` selects the same release snapshot in both marketplace catalogs.

## [1.3.5] — 2026-12-12

### Added

- Add a user-triggered project Action command for Codex. Prepare a worktree request from the original chat, run it from the project environment, and verify the resulting checkout before continuing. TaskFlow uses the repository's `.worktrees` and existing baseline, reuse, and ownership checks. [#169](https://github.com/hkwuks/TaskFlow/pull/169)
- Discover GitHub and GitLab PR/MR templates, Issue templates, and CI configuration during repository preflight. Validate draft content before submission, and generate starter CI from an existing tracked Bash check script when authorized. Add TaskFlow's Bug report and Feature request Issue forms. [#170](https://github.com/hkwuks/TaskFlow/pull/170)

### Fixed

- Report missing `CONTRIBUTING.md` and `CODE_STYLE.md` for the intended repository before planning. Plan approval checks the recorded decision for each applicable missing rule, including in declared subprojects. [#168](https://github.com/hkwuks/TaskFlow/pull/168)

### Installation and known limitations

- Both marketplace catalogs select the single annotated `v1.3.5` tag. For version-pinned installation, use the instructions for the chosen Agent at that tag.
- In Windows Codex, the actual worktree command ran in the original chat's integrated terminal, and the native project menu ran a separate probe. Full verification of the configured production Action from the native menu, repeat continuation, and preservation of existing Actions remains open as TaskFlow Todo `TF-20261211-9b4151`.

### Verification

- Ubuntu, Windows, and repository checks passed on `main@3301fd311e9c744861d2feebf92cebe95badc5b5`. GitHub canceled the main macOS job twice before assigning a runner. With maintainer approval, this release uses the passing macOS check from PR #169 at `bdec09917f2be8deff1f5c33ea7fb1cfb9c73752`; Git verified that the two file trees are identical. [Main Hooks](https://github.com/hkwuks/TaskFlow/actions/runs/48811943443) · [PR Hooks](https://github.com/hkwuks/TaskFlow/actions/runs/48811822483)
- Focused regressions covered direct worktree creation and retry, GitHub and GitLab asset discovery, rejection of empty submissions, execution of real check commands, and shared entry points for all five supported Agents.
- The release commit contains only version metadata, installation examples, marketplace references, and this changelog. Local checks cover repository state, release metadata, Skill formatting, and whitespace.

### Release

- Tag `v1.3.5` selects the same release snapshot in both marketplace catalogs.

## [1.3.4] — 2026-12-10

### Fixed

- Read project declarations from `.taskflow/projects` at the Git root, with one repository-relative project directory per line. A checkout with the old path receives migration guidance. When both paths exist, `.taskflow/projects` is authoritative. [#167](https://github.com/hkwuks/TaskFlow/pull/167)
- Verify archived worktree ownership against the declaration stored in its Git commit. This keeps legacy archives eligible for discovery and handoff when the existing ownership checks pass.

### Installation and migration

- If your repository uses `.taskflow-projects`, create the root `.taskflow/` directory, move the declaration to `.taskflow/projects`, and commit the move to the development base. Reuse the existing project entries.
- Both marketplace catalogs select the single annotated `v1.3.4` tag. Refresh the marketplace to update. Use the same tagged checkout for dsh and Trae.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/48492152613) passed on merged base `aa578c9ea2ab64aac43777b49581290c3bfa1fe6`, including Ubuntu, macOS, and Windows smoke checks.
- Project scope, migration, and legacy worktree handoff were exercised by Git fixtures. The five Agent entry points were checked with configuration and event fixtures.
- This release commit contains version metadata, installation samples, catalog references, and this changelog. Local release checks cover repository state, catalog consistency, Skill metadata, and whitespace.

### Release

- Tag `v1.3.4` selects the same release snapshot in both marketplace catalogs.

## [1.3.3] — 2026-12-10

### Fixed

- Use repository-declared project roots from `.taskflow-projects` for task documents, Todos, and version checkpoints in repositories with multiple subprojects. TaskFlow reports undeclared document locations for review. [#166](https://github.com/hkwuks/TaskFlow/pull/166)
- Preserve project ownership and task evidence when archiving, reusing, or recovering a worktree. Report occupancy and storage failures separately, and restore the preceding task when a handoff fails late.
- Check project scope and worktree ownership before observable writes. Apply the same preflight through the explicit worktree command for writes the host cannot observe.
- Carry approved research deliverables into completion checks. Record actual evidence and review any remaining unknowns. Verify that recurring runs can fill missed periods, process new observations, and feed results back to the parent task.
- Remove the obsolete roadmap from the repository and treat its presence as optional in repository checks.

### Installation and known limitations

- Both marketplace catalogs select the same annotated `v1.3.3` tag. Refresh the marketplace to update or use the tagged installation instructions. dsh and Trae use the tagged checkout.
- Declare an existing subproject path to continue using its TaskFlow documents in place. For writes outside host event coverage, run the explicit worktree preflight.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/48483060627) passed on merged base `d8bc5d6dc9d522b09807319dd3f392525149ec14`, including Ubuntu, macOS, and Windows smoke checks.
- The five Agent integrations were checked with entry-point and event fixtures. Codex also completed a real scheduled wake against a replay of seven public CI records.
- This release commit contains only version metadata, installation samples, marketplace catalog updates, and this changelog. Local checks cover repository state, version and catalog consistency, Skill metadata, and whitespace.

### Release

- Tag `v1.3.3` selects the same release snapshot in both marketplace catalogs.

## [1.3.2] — 2026-12-03

### Fixed

- Verify which task was archived in a worktree before automatic discovery or explicit reuse can select it. Repository diagnostics use the same check, so another task's evidence cannot be assigned to an inherited archive. [#165](https://github.com/hkwuks/TaskFlow/pull/165)
- Retain the archive commit and trusted release when preparing a worktree for authorized local branch cleanup. Reuse a verified detached archive even when its commit is outside the new task's selected base.
- Restore a deleted original branch from a verified snapshot and refuse a same-name branch at another commit. Restore a trusted idle state after rollback when the original checkout and ownership still match.

### Installation and known limitations

- Both marketplace catalogs use the single annotated `v1.3.2` tag. Refresh the marketplace to update, or use the version-specific installation instructions. For dsh and Trae, use the same tagged checkout.
- Existing task documents need no migration. Reusing a legacy detached archive requires matching Git history, a surviving local archive ref, and a trusted release. The five Agent entry points were exercised with configuration and event fixtures.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/47059406395) passed on merged base `af3d393595099e5b6488ad5799114d4ab58a3825`, including Ubuntu, macOS, and Windows smoke checks.
- This release commit contains version metadata, installation examples, and this changelog. Local checks cover repository state, version and catalog consistency, Skill metadata, and whitespace.

### Release

- Tag `v1.3.2` selects the same release snapshot in both marketplace catalogs.

## [1.3.1] — 2026-12-02

### Added

- Run recurring research from an approved plan. Bind scheduled observations to the plan version and report coverage gaps. [#157](https://github.com/hkwuks/TaskFlow/pull/157)
- Carry reviewed research evidence into the PRD, Spec, and Plan. Use an executable built-in planning fallback when a dedicated research tool is unavailable. [#161](https://github.com/hkwuks/TaskFlow/pull/161) · [#162](https://github.com/hkwuks/TaskFlow/pull/162)

### Fixed

- Check declared repository requirements before approval and completion. Bind stage capabilities to a single invocation and the current artifact. Require an explicit disposition for each inherited task obligation when the version changes. [#158](https://github.com/hkwuks/TaskFlow/pull/158) · [#159](https://github.com/hkwuks/TaskFlow/pull/159) · [#160](https://github.com/hkwuks/TaskFlow/pull/160)
- Preserve a trusted worktree release when only the Git-registered path changes and report why discovery skips other candidates. An unverified historical release still requires confirmation before takeover. [#164](https://github.com/hkwuks/TaskFlow/pull/164)

### Installation and known limitations

- Both marketplace catalogs use the single annotated `v1.3.1` tag to select the plugin and catalogs. Refresh the marketplace to update, or follow the version-specific installation instructions. For dsh and Trae, use the tagged checkout. [#163](https://github.com/hkwuks/TaskFlow/pull/163)
- Existing tasks require no migration. Worktree verification exercised the configured entry points for Claude Code, Codex, CodeBuddy, dsh, and Trae using session event fixtures.

### Verification

- The [main Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/46881142786) passed on merged base `20f36299184e262ec502456ff39f21bb79fd854d`, including Ubuntu, macOS, and Windows smoke checks.
- This release commit contains metadata and installation documentation. Local checks cover repository state, version and catalog consistency, Skill validation, and whitespace.

### Release

- Tag: `v1.3.1`. The tag identifies the release commit and selects the same version in both marketplace catalogs.

## [1.3.0] — 2026-12-01

### Added

- Resume an approved research task by observation window. `task-run` records verified dates and outstanding gaps, preserves earlier checkpoints, and recognizes a repeated result. [#156](https://github.com/hkwuks/TaskFlow/pull/156)
- Inspect child tasks with `task-children`. The parent owner can see progress, gaps and evidence, including when a sibling is archived or unavailable.
- Connect an Agent's scheduler to `task-dispatch`. Manual and scheduled runs share the same window claim. After an explicit handoff, the previous worker cannot overwrite the new result.

### Installation and known limitations

- Existing tasks need no migration. Refresh the Claude Code, Codex or CodeBuddy marketplace and update the plugin. For dsh, install the full commit SHA of this release. For Trae, copy the skill and hook configuration from the tagged checkout and point the hook paths at it.
- Use one writing checkout per recurring study. Other machines can read committed checkpoints after synchronization. Enable each real schedule through its host. The integration tests exercise dispatch and recovery with synthetic data.

### Verification

- The [main workflow](https://github.com/hkwuks/TaskFlow/actions/runs/46614642191) passed all eight jobs on merged base `3aebd81`, including Ubuntu, macOS and Windows smoke tests. The [final PR workflow](https://github.com/hkwuks/TaskFlow/actions/runs/46612190794) also passed.
- The release changes the changelog, manifest versions and README version samples. The following commit updates the two marketplace pins. The local release checks cover repository state, version and pin consistency, Skill metadata and whitespace. The implementation smoke matrix is covered by the linked CI runs.

### Release

- Tag and [GitHub Release](https://github.com/hkwuks/TaskFlow/releases/tag/v1.3.0): `v1.3.0`. Both marketplace entries pin the full commit named by this annotated tag.

## [1.2.10] — 2026-12-01

### Changed

- Preserve planning drafts when undoing a promotion. Repository checks flag misplaced task documents and broken task references. [#152](https://github.com/hkwuks/TaskFlow/pull/152)
- Recheck TaskFlow intake when advice turns into implementation or delegated repository work. Read-only advice leaves project records untouched. [#153](https://github.com/hkwuks/TaskFlow/pull/153)
- Track worktree holders per session. Reuse an eligible released archive before creating a worktree, verify the selected development base against its remote, and stop before drafting when the base is stale. Existing tasks can continue offline. [#154](https://github.com/hkwuks/TaskFlow/pull/154) · [#155](https://github.com/hkwuks/TaskFlow/pull/155)
- Resume confirmed follow-ups by Todo ID, Plan version and workspace. TaskFlow commands and observable file edits reclaim the writer's session. Concurrent claims preserve both holders. [#155](https://github.com/hkwuks/TaskFlow/pull/155)

### Installation and known limitations

- No new dependency or task migration is required. Refresh the marketplace installation to pick up the new hooks and Skill. Trae copy-in users should update their copied files.
- A nested `tools.apply_patch` call changed the base checkout in the tested Codex session with TaskFlow 1.2.9 installed. Hard enforcement of that path with 1.2.10 has not been verified in a fresh Codex session. Use the workspace printed by TaskFlow.

### Verification

- Merged base `745c277e89c8c48746a22cec9a3ef332e77ffe4f`: [Hooks workflow](https://github.com/hkwuks/TaskFlow/actions/runs/46596165430) passed all eight jobs, including smoke on Ubuntu, macOS and Windows. The [PR code run](https://github.com/hkwuks/TaskFlow/actions/runs/46594355284) passed on Ubuntu, macOS and Windows. A separate Ubuntu stress check retained both worktree holders in all 150 paired claims.
- The release metadata changes only this changelog, manifest versions and README version samples. Local release checks passed: `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation and `git diff --check`. The implementation smoke matrix is covered by CI.

### Release

- Tag and [GitHub Release](https://github.com/hkwuks/TaskFlow/releases/tag/v1.2.10): `v1.2.10`. Both marketplace catalogs pin the full tagged commit.

## [1.2.9] — 2026-11-27

### Changed

- Correct Trae's English hook import label, documentation links and global configuration path. [#151](https://github.com/hkwuks/TaskFlow/pull/151)
- Audit the tip when a force push makes the previous commit unreachable, avoiding a false Todo audit failure. [#151](https://github.com/hkwuks/TaskFlow/pull/151)

### Installation and known limitations

- No new dependency is required. Trae documentation is based on its published documentation; end-to-end host installation was not tested.
- When the previous commit is unreachable, the Todo audit can inspect only the tip, not the unavailable range.

### Verification

- Merged main commit `0d464f036f1a3cc59905dc58e637a60361afa8ae` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/44921226987), including the smoke matrix, evals and Todo audit.
- The release commit changes this section, version literals and README version samples only; implementation smoke is covered by the CI above and is not repeated locally.
- Release preparation: `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation and `git diff --check` passed. Existing catalog pins are checked again after preparing the new tag.

### Release

- Planned tag: `v1.2.9`; tag and marketplace pins are pushed atomically after release-owner approval.


## [1.2.8] — 2026-11-21

### Changed

- Bind observed capability evidence to its task, version, stage, session and invocation, preventing unbound or other-stage records from releasing a document. [#150](https://github.com/hkwuks/TaskFlow/pull/150)
- Rename an explicitly reused archived worktree to reflect the new task, with recovery for interrupted handoffs. [#149](https://github.com/hkwuks/TaskFlow/pull/149)
- Explain WSL Git and Windows worktree metadata mismatches and recommend Git for Windows Bash; candidate idle status remains unknown. [#150](https://github.com/hkwuks/TaskFlow/pull/150)

### Installation and known limitations

- Historical unbound evidence is preserved but no longer proves an attributed invocation; use a supported stage context or declare an actual invocation, or use unaided when appropriate. No new dependency is required.
- Real Claude Code and other host event fields have not been validated end to end. Nonblocking ledger contention can drop observations; subagent internal events are not automatically attributed.
- Confirm a worktree is idle before handoff. The WSL diagnostic does not rewrite paths or determine whether a worktree is in use.

### Verification

- Merged main commit `8df876ad30d80370d3738fd1ed103321bb044318` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/44863558838), including Ubuntu, macOS and Windows smoke, evals and Todo audit.
- The release commit changes this section, version literals and README version samples only; implementation smoke is covered by the CI above and is not repeated locally.
- Release preparation: `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation and `git diff --check` passed. Existing v1.2.7 catalog pins are checked again after preparing the new tag.

### Release

- Planned tag: `v1.2.8`; tag and marketplace pins are pushed atomically after release-owner approval.


## [1.2.7] — 2026-11-20

### Added

- Allow an explicitly authorized, one-edit permit for named non-development documents in a TaskFlow base checkout. Unlisted paths, moves and deletions remain blocked. [#148](https://github.com/hkwuks/TaskFlow/pull/148)
- Discover archived worktree leads, including unmerged branches, and remind agents to inspect candidates before creating a worktree. [#148](https://github.com/hkwuks/TaskFlow/pull/148)

### Installation and known limitations

- No new dependency or global configuration is required. A document permit is not a security boundary against processes with the same filesystem permissions; it is consumed before later hooks or the edit completes. Shell and other unobserved writes remain outside the gate.
- Candidate discovery is advisory and does not establish that a worktree is idle or safe to reuse. Confirm its current task, ignored files and idle status before handoff. Existing host installations were not tested against this release.

### Verification

- PR head `00c3ddcb1fd3f745795f98304208393596ade9e9` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/44667840963), including Ubuntu, macOS, Windows smoke, evals and Todo audit. Its tree matches merged main `05b13f330294fa581451c8ba494fbf1b06de6741`.
- The release commit changes this section, version literals and README samples only; the implementation smoke is covered by the CI above.
- Release preparation: `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation and `git diff --check` passed. The existing v1.2.6 catalog pins must be checked again after the new tag and pins are prepared.

### Release

- Planned tag: `v1.2.7`; tag and marketplace pins are pushed atomically after release-owner approval.


## [1.2.6] — 2026-11-19

### Added

- Handle user-selected existing Todos together in one task and worktree, without creating a summary Todo; keep individual item state and archive decisions. [#146](https://github.com/hkwuks/TaskFlow/pull/146)
- Reuse an idle worktree after its previous task is archived and committed. Start the next branch at a verified base commit, preserve task evidence in snapshots, and recover interrupted handoffs. [#147](https://github.com/hkwuks/TaskFlow/pull/147)

### Changed

- Stop after recording a Todo when the request is only to capture it; retain duplicate protection and similarity hints. [#145](https://github.com/hkwuks/TaskFlow/pull/145)
- Prefer safe, authorized native download caches across worktrees; keep mutable environments and build outputs isolated unless their tools support safe sharing. Retain worktrees separately from local branch cleanup. [#147](https://github.com/hkwuks/TaskFlow/pull/147)

### Installation and known limitations

- No new dependency or global configuration is required. A caller must confirm a worktree is idle; submodules and nonstandard Git metadata layouts are refused by the handoff. Cache reuse requires compatible tools and authorized paths; no SSD endurance measurement is claimed.
- GitHub and GitLab remote Todo transitions were tested with mocked services, not live Issue writes. Observable hook evidence depends on the host; concurrent or unobserved events may not be recorded.
- A merged local branch is deleted only after its ancestry in the current remote base is verified and Git accepts `branch -d`; squash or rebase merges can leave a branch to preserve.

### Verification

- Merged main commit `13ab1008caccb6efa1cabdf25f7a8247737d23e0` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/44484694045), including Ubuntu, macOS, and Windows smoke, evals, release, and Todo audit.
- The release commit changes this section, version literals, and README version samples only; full smoke is not repeated locally because three-platform CI covers the implementation.
- `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation, and `git diff --check` passed during preparation. The existing v1.2.5 catalog pins were validated and must be checked again after the new tag and pins are prepared.

### Release

- Planned tag: `v1.2.6`; the tag and marketplace pins are pushed atomically after release-owner approval.

## [1.2.5] — 2026-11-17

### Added

- Optional GitHub and GitLab Issues as a project's Todo source, including multiple repositories, self-hosted instances, explicit migration, TaskFlow stage labels, and recovery for uncertain writes. Local mode remains the default. [#143](https://github.com/hkwuks/TaskFlow/pull/143)
- Optional read-only Issue snapshots containing only source order, Issue number, state and update time; titles, bodies and labels are excluded.

### Changed

- Treat TaskFlow document outlines as required minimum content and allow useful sections and examples from tools and skills, with detail proportional to task complexity. [#144](https://github.com/hkwuks/TaskFlow/pull/144)
- Preserve fenced examples during task approval, progress, versioning and archive operations, and reject ambiguous lifecycle records rather than treating examples as real approvals or steps. [#144](https://github.com/hkwuks/TaskFlow/pull/144)

### Installation and known limitations

- Remote mode requires the appropriate authenticated `gh` or `glab` CLI and repository permissions; existing local Todo files are retained and migration is explicit.
- Issue writes are not atomic across clients; do not migrate the same Todo concurrently from multiple worktrees or machines. User or external edits can remove migration markers. Real GitLab, self-hosted instances and remote writes were not exercised against live services.
- Real-host end-to-end behavior using external skills to produce task documents remains unverified. Metadata-only snapshots remain subject to activity-metadata exposure.

### Verification

- Merged main commit `50441852de1946fc22db067fb3c224db41e4b15c` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/44005551672), including Ubuntu, macOS and Windows smoke, evals, release and Todo audit.
- The release commit changes only this section, version literals and README version samples; the smoke suite is not repeated locally because three-platform CI covers the implementation.
- `hooks/release-check .`, Skill quick validation and `git diff --check` passed during preparation. `hooks/repository-check .` returned `needs-user-input` because this release checkout is detached and has no upstream after avoiding a new release branch; it also reported an unrelated dirty worktree, which was preserved. Marketplace pins must be checked again after the new tag and pin are prepared.

### Release

- Planned tag: `v1.2.5`; the tag and marketplace pins will be pushed atomically after the release commit is approved.

## [1.2.4] — 2026-11-13

### Added

- **Git checkpoints for task versions.** Check for a committed repository rollback point before a task version advances or completes; versions changing only their own task documents and the Todo entry do not require an empty commit. [#140](https://github.com/hkwuks/TaskFlow/pull/140)
- **Opt-in diagnostic logs.** Record allowlisted event categories and export them to a user-specified new local file. Logging is off by default and excludes prompts, commands, paths, code, personal information, keys and tool output. [#141](https://github.com/hkwuks/TaskFlow/pull/141)

### Changed

- Remind agents to match each stage's actual work against available capabilities and review results against the confirmed scope. Clarify that specification writing and testable acceptance criteria fit the design phase. [#142](https://github.com/hkwuks/TaskFlow/pull/142)
- Launch Codex Windows hooks through `cmd.exe` to avoid the PowerShell command parsing failure. [#141](https://github.com/hkwuks/TaskFlow/pull/141)

### Compatibility and known limitations

- Diagnostic logging is asynchronous and best effort, stops near 1 MiB and may lose events. Export requires a filesystem that supports hard links. Shell-command skill mentions are fixed categories, not proof that a skill was read or adopted.
- The real Codex test verified session and prompt events; real tool-call events and other host sessions have not been verified end to end. Actual capability selection, skill contribution and artifact quality remain to be evaluated in use.
- Git checkpoint checks exclude Git-ignored files. Submodule ignore rules and subdirectory-root behavior have an open follow-up (`TF-20261112-f593c5`).

### Verification

- Pre-release main commit `ebd31f2a8f18999f41e98eb7bcb9c5624a35d15a` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/43382216161), including Ubuntu, macOS and Windows smoke, evals, release, CI reuse and Todo merge audit.
- The release-only commit changes this section, version literals and README version samples; the smoke suite is not repeated locally because the three-platform CI covers the implementation.
- `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation and `git diff --check` passed during preparation. The release check verified the existing v1.2.3 catalog pins and must be repeated after the new pins are set.
- At the user's direction, preparation used the existing project-internal worktree on a local branch tracking `origin/main`; the base checkout and another worktree with local changes were left untouched.

### Release

- Planned tag: `v1.2.4`; after release-owner approval the tag and two marketplace pins are published atomically.

## [1.2.3] — 2026-11-11

### Changed

- On task version changes, retain still-valid requirements, design, decisions, constraints and completed Plan steps, and review the new documents against the superseded version before approval. Changes and retirements remain possible with a stated reason. [#139](https://github.com/hkwuks/TaskFlow/pull/139)
- When a Todo ID is known, use the existing bounded `task get` command to retrieve its entry; overlap reviews still inspect all relevant entries and repository-wide reviews can read the full file. [#138](https://github.com/hkwuks/TaskFlow/pull/138)
- Reuse a user's already explicit decision on overlapping Todo items rather than asking again; keep the full archive transaction in one place. [#136](https://github.com/hkwuks/TaskFlow/pull/136)

### Compatibility and known limitations

- Version retention and comparison are agent guidance and semantic review, not an automatic gate against subsequent rewriting. Tests establish the version command's mechanical preservation, not that agents always follow the guidance.
- Actual adoption of bounded Todo retrieval and guidance, subagent cost across tasks, and any effect on external-search behavior remain under investigation. One controlled subagent comparison is insufficient for a general rule.
- The Codex desktop direct-edit hook probe remains unresolved; shell writes remain outside its direct-edit coverage. No new installation command or global configuration change is required.

### Verification

- Pre-release main commit `3d662c15b5561bbd07224971e034c07aaf0a01a3` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/43000277140), including Ubuntu, macOS and Windows smoke, evals, release, CI reuse and Todo merge audit.
- The release commit changes this section, version literals and README version samples; the smoke suite is not repeated locally because the three-platform CI covers the implementation.
- `hooks/repository-check .`, `hooks/release-check .`, Skill quick validation and `git diff --check` passed during preparation; `hooks/release-check` checked the existing v1.2.2 pins and is repeated after updating them.

### Release

- Planned tag: `v1.2.3`; the tag and two catalog pins are published atomically after release-owner approval.

## [1.2.2] — 2026-11-10

### Changed

- Task promotion reports the actual worktree path and branch for the agent to share with the user; task closeout guidance includes checking and safely cleaning merged worktrees and local branches. [#134](https://github.com/hkwuks/TaskFlow/pull/134)
- Todo similarity suggestions recognize Chinese text as well as English; candidates are suggestions and are not merged automatically. [#133](https://github.com/hkwuks/TaskFlow/pull/133)
- PRs with a verified matching baseline can reuse successful checks for subsequent task-document-only changes; when the evidence is insufficient, checks run normally. [#135](https://github.com/hkwuks/TaskFlow/pull/135)

### Fixed

- Apply the direct-edit discipline guard to capability declarations as well as evidence and released records. [#132](https://github.com/hkwuks/TaskFlow/pull/132)

### Compatibility and known limitations

- A real Codex desktop probe did not block a nested `apply_patch` edit; whether the desktop host loaded, matched, or dispatched the hook remains unverified. The guard is not a filesystem sandbox, and arbitrary shell writes remain outside its direct-edit coverage. Follow-up: `TF-20261110-0c7346`.
- Actual desktop display of the worktree guidance and a live post-merge CI reuse scenario remain to be verified. No installation or global configuration change is required.

### Verification

- Pre-release main commit `085b7f97ea6f0ae7e093c7d8adffe9470da52a5d` passed [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/42805695738), including Ubuntu, macOS and Windows smoke, evals, release, CI reuse and Todo merge audit.
- The release commit changes only this section, version literals and README version samples; the smoke suite is not repeated locally because the three-platform CI covers the implementation.
- `hooks/repository-check .`, `hooks/release-check .`, skill quick validation and `git diff --check` passed during preparation. The release check verified the previous catalog pins; it is repeated after the new pins are set.

### Release

- Tag: `v1.2.2`; GitHub Release: https://github.com/hkwuks/TaskFlow/releases/tag/v1.2.2. The catalog pins are published atomically with the tag.

## [1.2.1] — 2026-11-10

### Added

- **Base-checkout edit guard.** Observable file edits in a TaskFlow base checkout are refused; use a task worktree for development. Direct Todo intake remains available. Claude Code and Codex also receive a best-effort asynchronous warning when the base checkout is already dirty after a shell call. The warning does not attribute changes to that call. [#128](https://github.com/hkwuks/TaskFlow/pull/128)
- **Explicit capability-use declarations.** `hooks/task declared <stage> --capability <name>` records an actual use that the host cannot observe separately from host-observed calls and unaided work. Approval checks the task, version, stage and capability, and reports the source. [#130](https://github.com/hkwuks/TaskFlow/pull/130)
- **Capability selection guidance.** The existing task entrance and planning prompts and a successful `task promote` offer a short, non-blocking reminder to consider relevant capabilities available in the host. No per-tool watcher or mandatory tool list is added. [#131](https://github.com/hkwuks/TaskFlow/pull/131)
- **Architecture overview.** The English and Chinese READMEs show the workflow, capability guidance, and Plan Review. [#129](https://github.com/hkwuks/TaskFlow/pull/129)

### Changed

- Codex capability evidence is wired for MCP calls and subagent starts; dsh handles its lowercase skill and file-tool events and forwards external-lookup events. Existing capabilities are documented per host rather than presumed to work identically. [#130](https://github.com/hkwuks/TaskFlow/pull/130)

### Compatibility and known limitations

- Existing workflows that edit the base checkout through an observed file-edit tool can now be refused; use a linked worktree. Release edits may also be affected. The guard is not a filesystem sandbox: shell operations, hardlinks, and other unobserved paths can bypass it.
- The asynchronous dirty-check is a status reminder, not a before/after comparison. Ignored files and changes that disappear before the check may be missed; notifications can repeat.
- Declarations are claims by the agent, not independently observed calls. The new declarations file is not yet covered by the direct-edit discipline guard applied to the older evidence files; that guard does not cover arbitrary shell writes either. Follow-up: `TF-20261110-0c7346`.
- New host-event wiring and asynchronous warning delivery have synthetic and CI coverage, but have not been validated end to end in every real host. The effect of the guidance on actual Codex tool selection has not been measured. These limits are tracked in `TF-20261110-0c7346`.
- No new installation command or global configuration change is required. Codex and CodeBuddy version strings retain host cachebuster suffixes.

### Verification

- The pre-release `main` commit `433b45f6bf24265fedd77f535582b5ce50c1cabf` passed the full [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/42775484896), including Ubuntu, macOS and Windows smoke, evals, release and Todo merge audit.
- The release-only commit changes version literals, README version samples and this section. The full smoke suite is not repeated locally because the three-platform matrix covered the implementation on the pre-release commit.
- `hooks/repository-check .` and `hooks/release-check .` — `STATUS: pass` during preparation; the latter checked the existing v1.2.0 catalog pins and must be repeated after updating the pins. Skill quick validation and `git diff --check` passed.

### Release

- Tag: `v1.2.1`; GitHub Release: https://github.com/hkwuks/TaskFlow/releases/tag/v1.2.1. The tag identifies the release commit; the catalog pins are published atomically with it.

## [1.2.0] — 2026-11-08

### Added

- **A Plan is reviewed before it is approved, and the verdict has a consequence.** Phase 4 ended at `plan.md` and the next thing that happened to it was approval — nothing in between read the Plan itself. Phase 6 reviews code and acceptance, by which point the approval has already made the Plan authoritative, so three kinds of Plan defect were locked in before anyone looked: an acceptance criterion no Step covers, a Step whose `Verification` cannot verify its own `Acceptance`, and a Step that makes a later check go green by editing what it reads.

  `## Plan Review` now sits above `## Approval` with four lines — `Verdict`, `Coverage`, `Verifiability`, `Layer ownership` — and `task approve` refuses a section that is absent, empty, or answers fewer than all four. **The verdict is what makes it a review rather than a checklist**: `needs revision` stops the approval, so "reviewed" and "reviewed and found wanting" no longer both reach `approved`. The vocabulary is two words because the command cannot weigh an argument, and a scale it cannot read is a number it would ignore.

  How the verdict is reached is specified too, because naming the fields is not the same as saying how to arrive at them: three ordered passes over the Plan — coverage criterion by criterion (written as a mapping, which a reader can check, rather than "all covered", which they cannot), then each Step's `Verification` against its own `Acceptance`, then the intended edits read for what they touch. A finding is fixed before the verdict, not reported instead of it, and the review then restarts at the first pass. `promote` scaffolds the four lines, because a section the workflow never mentioned is one every author fails on once.

- **The workflow can now name a capability that investigates a cause, which is what a fix request needs and did not have.** `SKILL.md` lists `bug fix` among the request types TaskFlow applies to, and then routed it exactly like a feature request. The phase table offered seven phases and a concept class for each, and none of them was *find out why this is broken* — so every class on offer described writing documents, and the most available action was always an edit to one. Measured before the change: `reproduc*` appeared once in `SKILL.md`, in the definition of `blocked`, and nothing under `hooks/` read `git diff`.

  `concept_class_re` gains `root cause` and `defect investigation`, `task intake` and `task promote` take `--kind defect|capability|internal`, the PRD gains a `## Task Kind` section, and `task approve` refuses a task declared `defect` whose `[PRD]` line names nothing that investigates a cause. `capability-gate`'s PRD message lists the new classes as well, since a class the block message omits is, to the agent reading it at that moment, a class that phase cannot find.

  **The fix adds no debugging method, and that boundary is the point.** `SKILL.md` states that TaskFlow is the lifecycle and artifact layer, not the expert-capability layer: reproducing first, tracing a value back, one hypothesis at a time, a red-green pair — all of it belongs to whatever capability gets invoked. What the workflow was missing was the ability to name one, and the check asks only that, never how. A defect task with nothing available records the absence deliberately through `unaided PRD --considered 'root cause investigation'`.

- **dsh installs from a pinned Git commit, and the package ships only what it runs.** The documented command named an npm package that returns 404. `dsh plugin --profile <name> <args>` forwards to pnpm, so it accepts a Git source, and the install line is now `dsh plugin --profile web add github:hkwuks/TaskFlow#<40-character-sha>` with the sha taken from the release tag. The pin is not decoration: pnpm follows the default branch when a Git dependency carries no commit, so an unpinned line would install whatever `main` happened to be at install time.

  `package.json` gains a `files` whitelist (`dsh/`, `hooks/`, `skills/`, `README.md`, `LICENSE`), which takes the published bundle from 5.3 MB to about 1 MB, and `hooks/release-check` now asserts it keeps those three directories and drops `TaskFlowDocs/`, `evals/`, and `tools/`.

### Changed

- **`task unaided` and `task external` resolve the task from evidence instead of directory order.** Both carried a copy of the same loop, which answered "which task is this for?" with whichever `TaskFlowDocs/*/` expanded to first alphabetically — unrelated to the caller's directory, branch, or intent. The name it picked is what `unaided` writes into the release row that `approve` reconciles against, so a wrong name credited one task's stage evidence to another and could let a task be approved on a record that was never its own.

  One resolver now answers in three steps: `TASKFLOW_TASK_ID` when set, then the caller's own directory, then the single active task. Anything else refuses with exit `2` and lists the tree's tasks rather than guessing. `external` turned out never to use the resolved name at all — its store is keyed to the git directory — so it only needed the emptiness check.

- **The release checklist no longer asks for a manual catalog check that could not gate anything.** It ran after the atomic tag push, by which point the tag is already immutable and public, so its failure had no defined response — a step that runs after the irreversible act is not a check but a note that a check was skipped. `release-check` decides catalog correctness: whether each `ref` names the release tag and whether that tag resolves to the `sha` recorded beside it, which is the whole of what a manual pass could find offline. The same paragraph corrected a false premise — there are two catalogs, not three, since `.codex-plugin/` hosts none.

- **Docs describe the command signatures the code actually has.** `hooks/README.md` and `references/runtime.md` documented `promote` without its now-required `--kind`, and `runtime.md`'s intake row omitted its optional one.

### Fixed

- **The Plan Review verdict is read in awk, because BSD sed has no `\+`.** The two-word branch used `sed 's/…[[:space:]]\+…/\1/p'`, and `\+` is a GNU extension: macOS's BSD sed reads it as a literal plus, so the branch matched nothing and the verdict came back empty. The CI matrix caught it — ubuntu and windows passed, macos failed on the single case that exercises a two-word verdict — after the whole suite had passed locally, which is the case the matrix exists for. awk splits on runs of whitespace by definition, so the phrase boundary needs no escape at all.

### Compatibility

- **`task promote` now requires `--kind`, so an existing `promote` invocation fails until it supplies one.** This is a real break for any script, hook, or document that calls `promote` with the old signature: `bash hooks/task promote <todo-id> <task-id> <small|large>` now exits 1 with `promote needs --kind, one of: defect capability internal`. The fix is to append `--kind capability` for an ordinary task, or `--kind defect` when the request is to fix something already wrong. `task intake` is unaffected — `--kind` is optional there and defaults to `capability` — and so is every other command.
- **`task approve` refuses more documents than before.** It now requires a filled `## Plan Review` section, and for a task whose PRD declares `- Kind: defect`, an `[PRD]` line naming an investigation class. Tasks already approved keep their approval; a Plan version that is reapproved has to satisfy both.
- **A PRD with no `## Task Kind` is not refused.** It was written before the field existed, and refusing it would rewrite history to fit an implementation. The same holds for any value other than `defect`: only an explicit declaration opts a task into the stricter check.
- **`concept_class_re` gained two entries and lost none.** They were appended rather than reworded because `released` rows record the class a task declared and outlive the regex — rewording an existing entry would fail every archived task's `--considered` against a validation it once passed.
- **No install command changes, no rename, no manifest shape change, and no hook gains an interpreter dependency.** The new code is POSIX shell and POSIX awk; every `hooks-*.json` wiring file is untouched.

### Verification

- `bash hooks/release-check .` — `STATUS: pass` (re-run on the pushed `main`).
- `bash hooks/repository-check .` — `STATUS: pass`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally for the release commit, and recorded as skipped.** The release commit's difference from `bf52bc8` — the last commit on `main` before this release began, CI run [`42388955431`](https://github.com/hkwuks/TaskFlow/actions/runs/42388955431), every job `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads. The commit after it moves only the two marketplace catalogs.
- Every change this release ships ran the full matrix on its own pull request: #123 (`35b781c`, run [`42247688225`](https://github.com/hkwuks/TaskFlow/actions/runs/42247688225)), #124 (`4edad06`, run [`42371298233`](https://github.com/hkwuks/TaskFlow/actions/runs/42371298233)), #125 (`72ef7f5`, run [`42372724960`](https://github.com/hkwuks/TaskFlow/actions/runs/42372724960)), #126 (`7afa6b1`, run [`42379554070`](https://github.com/hkwuks/TaskFlow/actions/runs/42379554070)), and #127 (`e954722`, run [`42388717316`](https://github.com/hkwuks/TaskFlow/actions/runs/42388717316)). `smoke` on ubuntu, macos and windows each time, plus `evals`, `changes` and `todo-merge-audit`.
- Mutation checks are recorded in the tasks' Plans: the Plan Review gate (nine refusals, six mutations), the task-kind branch (five mutations, each reddening a named assertion), the active-task resolver, and the dsh `files` whitelist.

### Known limitations

- **The Plan Review gate cannot judge whether a verdict is *right*.** A reviewer who answers `sound` over a Plan that does not solve the problem gets the approval it asked for. What the gate buys is that the question is unavoidable and the answer has a consequence — not that the answer is correct.
- **The task-kind check asks whether an investigation was named, never whether it was any good.** A capability whose name matches the vocabulary passes. Closing that would mean writing an investigation method into TaskFlow, which its own layer boundary forbids.
- **A layer-boundary classification and Phase 5's prohibition remain judgements, not checks.** No hook can tell whether a change crossed a boundary or whether an intermediate value was edited to make a check green. Phase 6 item 9 makes the quiet version visible in review; nothing refuses the edit.
- **dsh still has no tool-call event wired**, so its stage evidence comes only from `hooks/task unaided`.

### Release

- **Tag `v1.2.0` names `c00fc4161ba18707d5a70414ac452971981441f0`; the pin commit is `505c008`; the GitHub Release is https://github.com/hkwuks/TaskFlow/releases/tag/v1.2.0.** Both catalogs were pushed with the tag in one atomic push (`git push --atomic origin main refs/tags/v1.2.0`). `bash hooks/release-check .` re-run on the pushed `main` reports `STATUS: pass`.

## [1.1.15] — 2026-11-05

### Added

- **The large/small question is asked by layer boundary, not by file count.** Phase 3's classification read "multiple modules/files, architecture/API/data-flow changes, …" first, which made a file count the natural test and let the expensive case through: one edited file that quietly redefines what the next layer may assume. The criterion is now stated as *the first question is whether the change crosses a layer boundary* — a one-file edit that alters what one layer hands another is large; a five-file edit entirely inside one layer's private implementation need not be. Small now requires **all three** of: no cross-layer contract change, no external interface change, and a result verifiable from inside one layer. File count and elapsed time stay as supporting signals, named as never sufficient on their own.

  `references/artifacts.md` says what the two Spec sections that carry this must answer: `## Architecture Boundaries and Responsibilities` states for every touched layer what it *is* responsible for, **what it is explicitly not responsible for**, and which direction dependencies run; `## Interfaces, Data Flow, and Contracts` gives the producer-guarantee / consumer-allowance contract in both directions at every touched boundary. The sections are told not to restate the directory layout, which `## Project Structure / Affected Files` already lists.

- **A failure is fixed in the layer that owns it, and Phase 5 now prohibits the alternative outright.** Adjusting an intermediate value, a serialized form, a fixture, an error message, or an assertion's input so a downstream check goes green is not a fix — it is a false claim that the layer below is correct, made in the one place nothing checks, and the Skill now names it as goal deception and prohibits it however small the edit and however passing the suite afterwards. The accompanying reasoning is the distinction the rule turns on: a symptom's location and a failure's location are different facts, the red check sits where the wrong value was *noticed* while the defect sits where it was *produced*, and the architecture sections are what make the producing layer findable. Phase 6 gains a matching review item — **what the change touched to make the checks pass** — naming every modified intermediate value, fixture, or existing expectation in the diff with the layer that owns it.

  The boundary is stated with it, because a rule this broad is otherwise read as forbidding legitimate work: a test that was wrong about the contract, a fixture that encoded an assumption the Spec has now changed, and an expectation the approved requirement genuinely redefines are all legitimate and all recorded under the new item. What is prohibited is the quiet version — editing the thing a check reads, saying nothing, and letting the green be the only statement made.

### Changed

- **The teardown message deletes the merged branch in the same step, and `repository-check` reports what is left.** `git worktree remove` never deletes a branch — `git worktree` only owns the checkout — and the old message said so and then left the branch alone, which is what let them accumulate: nine on one machine by 2026-10-18, three more by 2026-11-04, and once the directory was gone nothing reported them any more. The message now prints both commands in order, and `-d` (never `-D`) is the safety argument it carries: it refuses an unmerged branch, so the pair succeeds on a merged one and stops with `not fully merged` on an unmerged one, keeping the branch and saying why. Order matters for the same reason in reverse — the branch is still checked out until the removal runs.

  `hooks/repository-check` gains a **Merged branches without a worktree** report beside the existing stale-worktree one: an ancestry test only, so a squash- or rebase-merged branch is a false negative and that is the safe direction; the base branch and every branch some worktree still has checked out are excluded; and it reports without deleting and without touching the exit code. Both reports are informational, and `CONTRIBUTING.md`, `SKILL.md`, and the new `hooks/README.md` wording say so.

- **The documentation states the three capability distinctions per host instead of conflating them.** The READMEs, `hooks/README.md`, and `references/runtime.md` described the pre-write gate as if recording, refusing, and external lookup were one capability, which is how Codex spent a month recorded as ungated. Each is now stated where it actually runs: `capability-evidence` records on Claude Code, CodeBuddy, and Trae; `capability-gate` refuses on those three plus Codex CLI, where it matches `PreToolUse` on `apply_patch` and reads target paths out of the patch text (one of **two input shapes**, not a host branch); `external-evidence` runs on every host whose tool events are wired, which is all but dsh. Codex records no capability invocation, so a stage there is released by `hooks/task unaided`. The `hooks/README.md` and `runtime.md` directory trees now name the events each wiring file actually carries.

- **`CONTRIBUTING.md` asks which of the repository's three rule sets a change belongs to.** This repository is the plugin and also holds the templates it hands to other repositories and its own development conventions, and the three differ in **who is affected** rather than in which directory holds the file — `hooks/templates/` sits beside `hooks/` and is not plugin code. The new section gives the three-row table, states that the criterion is who-is-affected (with the directory trap named), states that the three are not interchangeable in either direction, and asks for the row to be recorded in the Plan because it decides the Plan's scope.

### Fixed

- **The Codex install instructions no longer say the gate cannot be wired there.** Both READMEs described Codex's wiring as `SessionStart` only and pointed at a limitation; the gate has been wired on `apply_patch` since before this release, and the limitation that remains is the recorder, not the gate. The paragraph now names the four wired events and states that Codex records no capability invocations.

### Compatibility

- **No install command changes, no rename, no manifest shape change, and no hook gains an interpreter dependency.** The new code is POSIX shell and POSIX awk, and every `hooks-*.json` wiring file is untouched by this release.
- **`hooks/archive`'s teardown message gains one line.** It prints from a linked worktree only, so a repository that never made one sees byte-identical output.
- **`hooks/repository-check` gains one report.** It is informational, never sets the exit code, and never deletes anything; its output for a repository with no loose branches reads `Merged branches without a worktree: none`.
- **Three rules in `skills/taskflow/SKILL.md` now bind more tasks.** A change that crosses a layer boundary needs `spec.md` where a file count previously said it did not; Phase 5 prohibits a class of edit it previously did not name; Phase 6 item 9 asks for a review of what was touched to make checks pass. Existing approved tasks are not re-evaluated.

### Verification

- `bash hooks/release-check .` — `STATUS: pass` (re-run on the pushed `main`).
- `bash hooks/repository-check .` — `STATUS: pass`, with all four housekeeping reports reading `none`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally for the release commit, and recorded as skipped.** The release commit's difference from `6f1a3dc` — the last commit on `main` before this release began, CI run [`42049915612`](https://github.com/hkwuks/TaskFlow/actions/runs/42049915612), 7/7 `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads. The commit after it moves only the two marketplace catalogs.
- Every change this release ships ran the full matrix on its own pull request: #121 (`62f9814`, run [`42044791869`](https://github.com/hkwuks/TaskFlow/actions/runs/42044791869)), #122 (`867debb`, run [`42049076206`](https://github.com/hkwuks/TaskFlow/actions/runs/42049076206)), and the earlier two on this range — #119 (`2c69fc0`, run [`41848560436`](https://github.com/hkwuks/TaskFlow/actions/runs/41848560436)) and #120 (`c50f5ca`, run [`41848604481`](https://github.com/hkwuks/TaskFlow/actions/runs/41848604481)). `smoke` on ubuntu, macos and windows each time, plus `changes` and `todo-merge-audit`.
- Mutation checks are recorded in the tasks' Plans: the merged-branch report (a fixture branch that was already merged, which asserted nothing until it was rebuilt from a commit of its own), the teardown message (inverting the `branch survives` assertion; a `-D` offering check), and the rule-target section (deleting the criterion sentence, deleting a table row, and deleting the whole section each reddened its own named assertion).

### Known limitations

- **The layer-boundary classification is a judgement, not a check.** No hook can tell whether a change crossed a boundary, so the rule depends on the Agent reading it. That is the deliberate choice: the alternative was a file-count heuristic, which is the signal the rule exists to demote.
- **Phase 5's prohibition is not machine-enforced either.** Item 9 asks the reviewer to name the layer that owns each modified intermediate value, which makes the quiet version visible in review, but nothing refuses the edit.
- **The new `repository-check` report uses ancestry only.** A squash-merged or rebase-merged branch shows as unmerged and is therefore not reported. The alternative — reporting by subject or patch-id — risks naming a branch that still holds the only copy of a commit, which is the direction that loses work.
- **dsh still has no tool-call event wired**, so its stage evidence comes only from `hooks/task unaided`. The reason is unchanged and is a case-sensitivity mismatch in the tool names, not a missing event.
- **The Codex gate reads target paths from patch text and is documented, not measured on a real Codex.** It has smoke coverage; a real Codex install exercising it end to end is still outstanding.

### Release

- **Tag `v1.1.15` names `TAG_COMMIT_SHA`; the pin commit is `PIN_COMMIT_SHA`; the GitHub Release is `RELEASE_URL`.** Both catalogs were pushed with the tag in one atomic push. `bash hooks/release-check .` re-run on the pushed `main` reports `STATUS: pass`.

## [1.1.14] — 2026-11-04

### Added

- **A prompt with no task in flight now states the entrance rule, in the one place a line can arrive with the instruction.** `hooks/prompt-reminder` previously spoke only while a task was `in_progress` or `checking`, and was silent for the state that actually preceded the failure it exists for. Measured 2026-11-03, session `272bb345`: the session had been given the task state twice (startup and after a compaction), the user then said *"修D1"*, and the Agent skipped intake, promotion, PRD/Plan, approval and the worktree, editing a tracked source file in the base checkout. Every other hook was silent for a structural reason rather than by oversight — the capability gate judges by stage-document basename, and `task promote` checks the tree only when somebody calls it. `SessionStart` injects *state*, not a gate, and the sentence that was supposed to cover it ("applicable work is recorded first") is prose at the top of a long session, which a terse instruction displaces.

  When `summarize-state` reports `# TaskFlow (no active task)` — which it prints only for a repository that records work — the hook now names both commands (`task intake`, then `git worktree add`) and exempts read-only work. The reminder says "this work tree", not "this repository", because a base checkout whose task lives in `.worktrees/<slug>` looks exactly like this state and both readings are then true. A repository that has never used TaskFlow, one with a task at any phase, a cwd outside a repository, a non-`UserPromptSubmit` event and unparseable input all stay silent, which is the contract the hook already had.

### Changed

- **`CONTRIBUTING.md` releases the last push before a merge from waiting on CI, when every changed path is under `TaskFlowDocs/`.** A task's closing sequence ends with two pushes — the verification record and the archive — and each triggered a full three-host matrix over a diff the suite has nothing to say about. The rule is stated as a path set rather than a judgement, and it requires the code commit's CI to be green and named in the pull request body; a push to `main` still runs the full matrix. What it removes is the wait on the pull request, not the check.

  The path set includes `todo.md`, which an earlier draft excluded on the belief that the suite reads it as a general input. It does not: `hooks/smoke-test` reads `todo.md` at exactly two places, both inside the `## Item template` section, and `hooks/archive` rewrites entries under `## Items` and never touches the template. Excluding it would have released the rule from the only case it exists for.

### Fixed

- **The Todo merge driver resolves in one awk process instead of roughly a thousand, and leaves `%A` alone when it does not finish.** It was correct and unusably slow: every lookup was answered by a `grep | head | cut` pipeline, so a 125-entry `todo.md` across three sides cost about a thousand process starts — measured 2026-11-04 on Windows/Git Bash at 154–227 seconds for one merge. That is long enough for a caller to time it out, and an interrupted run left `%A` exactly as Git handed it over, so `git merge` reported success with one side's file and **no driver result**. Measured on the merge of PR #117: that merge commit's `todo.md` was byte-identical to the ours side, which cost a hand-written repair commit on `main`.

  Now at 1 second on the same input, with output byte-identical to the old implementation's on both the real merge inputs and a synthetic 125-entry fixture. The result is built beside `%A` and copied in only after the whole decision is made, so a run that dies partway leaves Git's original content where it was and its nonzero exit reports the failure. The matching rules themselves are unchanged: identity by ID token then heading, `## Removed` keyed `head:Removed`, deletion beating a lone live copy, tombstone bodies unioned by ID, order ours-then-theirs-only, and a record both sides changed still gets conflict markers and exit 1.

  Four implementation defects were found and fixed while getting there, each red before green: awk has no `k in arr[i]` slice test (flat `SUBSEP` keys instead); `next` on `FNR==1` swallowed each side's first line, which in this file is the `## Item template` heading; the heading key was prefixed `head:` twice; and splitting a whole record on spaces left `\n-` on every ID, so a tombstone could not match the live entry it replaces. The last one was caught by the existing smoke section, not by a new assertion.

- **A task that reached `main` without its archive was archived, and the record reconciled.** `2026-11-03-gate-stage-class` merged as PR #113 without running `task complete`, so the directory stayed active with both documents at `planning`. It is now under `achieved/`, its Todo entry is closed and linked.

### Compatibility

- **No install command changes, no rename, and no hook gains an interpreter dependency.** The four manifests keep their shape, every `hooks-*.json` wiring file is untouched, and the new code is POSIX shell and POSIX awk.
- **`prompt-reminder` adds one line to a hook that already ran on every prompt.** A repository with a task in flight sees byte-identical output. A repository that does not record work in TaskFlow sees nothing at all.
- **The merge driver's contract is unchanged.** Same argument order, same `%A`, same exit-code semantics, same matching rules — a repository already configured for `taskflow-todo` needs no reconfiguration.

### Verification

- `bash hooks/release-check .` — `STATUS: pass` (re-run on the pushed `main`).
- `bash hooks/repository-check .` — `STATUS: pass`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally for the release commit, and recorded as skipped.** The release commit's difference from `aaaf4cb` — the last commit on `main` before this release began, CI run [`41816966078`](https://github.com/hkwuks/TaskFlow/actions/runs/41816966078), 7/7 `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads. The commit after it moves only the two marketplace catalogs.
- Every change this release ships ran the full matrix on its own pull request: #116 (`1b86905`, run [`41786276755`](https://github.com/hkwuks/TaskFlow/actions/runs/41786276755)), #117 (`35b8151`, run [`41788317606`](https://github.com/hkwuks/TaskFlow/actions/runs/41788317606), then `e110454` on the reconciled tree), #118 (`560ec0a`, run [`41814555598`](https://github.com/hkwuks/TaskFlow/actions/runs/41814555598)) — `smoke` on ubuntu, macos and windows each time, plus `changes` and `todo-merge-audit`.
- Mutation checks are recorded in each task's Plan: the entrance reminder (invert the state test; delete the read-only exemption), the merge driver (slow `emit()`; truncate `%A` on the refusal path). Every mutation reddened its own named assertion and was restored byte-identically.

### Known limitations

- **The entrance reminder does not refuse anything.** It replaces no signal at all with a signal. A hard gate at `PreToolUse` was offered and deliberately not chosen — recorded in `TaskFlowDocs/achieved/2026-11-04-skip-guard/prd.md` — and the upgrade path if the line proves too noisy is to fire only when the cwd is the base checkout.
- **The merge driver's failure assertion injects a refusal, not a kill.** `timeout 0` is not reliable on Git Bash, and a killed run and a refused run leave the same evidence — `%A` unchanged, nonzero exit — because both depend on the same write-once shape. The assertion tests that shape.
- **The CI-release rule is applied by a person, not by CI.** No job can tell whether a merge was covered by it, so it depends on the author checking `git diff --name-only <base>...HEAD`. Promoting it to a machine check is deferred.
- **Merged branches accumulate.** `hooks/task complete` and `hooks/archive` remove the worktree and deliberately leave the branch, which is right — the branch may hold the only copy of a commit, and `-d` is what refuses an unmerged one. But nothing reports the leftovers, and this release's own three branches were still present after their merges. Recorded as `TF-20261104-d535ae`.

### Release

- **Tag `v1.1.14` names `ca2d42e9aa4fdf4eedde3d73e3db7e5da271763c`; the pin commit is `9893567`; the GitHub Release is https://github.com/hkwuks/TaskFlow/releases/tag/v1.1.14.** Both catalogs were pushed with the tag in one atomic push. `bash hooks/release-check .` re-run on the pushed `main` reports `STATUS: pass`.

## [1.1.13] — 2026-11-04

### Fixed

- **The pre-write gate's block message now names every concept class its phase offers, not just the first.** `hooks/capability-gate` kept a hand-written `stage_class` that returned one class per stage, while the phase table in `skills/taskflow/SKILL.md` offers two for PRD: `requirements elicitation and framing` and `divergent exploration`. Measured 2026-11-03 while writing a task's own PRD — the gate blocked the write and offered only the converging class, so an agent set up to diverge was told to converge, which is the one instruction that makes the phase produce the wrong document. The block message is the only place the rule reaches an agent at the moment it matters, so a class the function omits is a class that phase cannot find. `stage_classes()` now returns the table's full list for PRD, Spec and Plan, and `stage_class()` takes its first entry, because `--considered` records the one class that actually applied and the copy-pasteable escape command still has to carry exactly one. Both block messages append the full list beside that command, and only when the stage offers more than one — the single-class stages, Spec and Plan, read byte-identically to before.

  `hooks/smoke-test` now compares the function against the phase table in both directions, the same way the vocabulary beside it is checked: a class in the table but not in the message is unreachable at the moment of writing, and one in the message but not in the table sends an agent after a phase that does not exist. Each stage row is located by its artifact cell rather than its phase number, because the document is what decides the stage.

- **A Task-version bump no longer demands a fresh stage record per stage for a changed version number and nothing else.** The idempotence key is `(task, version, stage)` while the evidence queue behind it is global and monotonic, so every bump spent N new evidence lines. Measured 2026-11-03 on a probe repository: v1 through v3 spent twelve evidence lines, eight of them duplicates, and not one a real capability invocation. `hooks/task approve` now falls back to `rel_inherit`, which returns the record this task wrote for the stage at the highest version **below** the current one — same task only, never a later version, never another task's row. It prints `stage [PRD] inherited from v1 (no record in v2)`, named rather than silent, because a stage that passes with no row at this version otherwise reads as a hole to anyone comparing `released` with the Plan. Inheritance spends nothing: no evidence line and no release row, so `highest released sequence == evidence line count` still holds and `recover` and `unaided`'s guard are unaffected. The refusal now says it looked at earlier versions too, rather than implying nobody ever declared the stage.

  The gate deliberately does **not** inherit, and the split is the point. Its rule is *one invocation cannot serve two stages*: within a single version the gate answers "has this stage been paid for", and inheriting there lets the second document of a version free-ride on the first one's call. `released` carries nothing that distinguishes "a new version" from "the second document of this version", so the gate cannot make the distinction and must not try. The residual cost is one real call or one declaration for the first document a bump actually touches — not N per stage.

- **A task's clone-local `sessions.md` now reaches the base checkout when the task is archived.** The file is excluded from Git rather than tracked, so it never enters the archive commit. It travelled inside the directory instead, and both ways that can end lose the record without reporting it: from a task worktree, `git worktree remove` deletes the directory and does not treat an ignored file as a reason to refuse; from the base checkout, a merge leaves the file behind in a directory that no longer exists elsewhere — a ghost `git status` cannot show. Both reproduced 2026-11-03, and this repository already had one ghost (`TaskFlowDocs/2026-10-29-schema-check/`), whose archive commit landed while its record did not. After the `mv`, `hooks/archive` now copies the named clone-local files to the base checkout, located through `commondir` in the absolute git dir, creating the base `achieved/<task>/` directory if absent — it does not exist until the merge, and the worktree is deleted before that, so waiting would mean never copying. The step is best-effort by design: an unwritable target prints one `archive note:` line and leaves the exit code alone, because archiving is a transaction over the directory move and the Todo entry and a resume record is neither. A task with no clone-local file produces no extra output and no empty base directory, and the carried copy stays out of `git status` exactly as the original did.

### Compatibility

- **No install command changes, no rename, and no hook gains an interpreter dependency.** The four manifests keep their shape, every `hooks-*.json` wiring file is untouched, and the new code is `git`, `awk`, `sed`, `grep`, `tr`, `cp`, `mkdir` and POSIX shell builtins.

- **An existing capability store needs no migration, in either direction.** `rel_inherit` only reads rows already written in the six-field format that shipped in 1.1.9, and it never adds one. A store with a five-field row still reports it as belonging to no task, unchanged.

- **`hooks/archive`'s file list is one explicit entry, `sessions.md`.** It is not "everything the exclude rules match": discovering that automatically needs `git check-ignore`, which answers per clone and so answers differently in a different checkout. A second clone-local file is a one-line addition to `LOCAL_ONLY_FILES`, recorded as deferred in the archived task PRD.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `bash hooks/repository-check .` — `STATUS: pass`, `Orphan task directories: none`, `Stale task worktrees: none`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally for the release commit, and recorded as skipped**, per the CI-first policy in `CONTRIBUTING.md` and `RELEASE.md`. The release commit's difference from `b6f3ae9` — the last commit on `main` before this release began, CI run [`41763283779`](https://github.com/hkwuks/TaskFlow/actions/runs/41763283779), 7/7 `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads: no `$repo/README`, `$repo/CHANGELOG`, `$repo/package.json` or `$repo/.*-plugin` path appears in `hooks/smoke-test`, and its release-surface coverage builds its own manifests and catalogs in a fixture rather than reading the shipped ones. The commit after it moves only the two marketplace catalogs, which `tools/workflow-affected` also does not put in the `smoke` set.
- The suite ran on all three hosts for every change this release ships, on the merge commits themselves: `b6f3ae9` (capability gate), `494f509` (archive), `fd8210c` (version-bump inheritance) — `smoke` on `ubuntu-latest`, `macos-latest` and `windows-latest`, plus `changes`, `release`, `evals` and `todo-merge-audit`. Each change also carries its own local evidence and mutation table in the Task Plan that landed with it (`TaskFlowDocs/2026-11-03-gate-stage-class/plan.md`, `TaskFlowDocs/achieved/2026-11-03-archive-local-files/plan.md`, `TaskFlowDocs/achieved/2026-11-03-version-bump-bookkeeping/plan.md`); every mutation reddened its own named assertion.

### Known limitations

- **The concept-class list still exists three times.** `stage_classes` in `hooks/capability-gate`, `concept_class_re` in `hooks/task`, and the phase table in `SKILL.md` are hand-kept copies. This release makes the gate's copy agree with the table and adds an assertion that keeps the two in step; it does not merge them into one source. That is a larger change, and `concept_class_re`'s own looseness is a separate problem — recorded as deferred in `TaskFlowDocs/2026-11-03-gate-stage-class/prd.md`.
- **`approve`'s inheritance is per task and per stage only.** A stage whose *class actually changed* between versions is not detected by the store. `approve` still reconciles the Plan's `Skills / Tools Used` line against the record, so a bump that really changed the class is refused there — that reconciliation is what makes the inheritance safe rather than blanket.

### Release

- **Tag `v1.1.13` names `9c56e81f5b500397d25b394d35bff1f22f627df2`; the pin commit is `ae5db2a`; the GitHub Release is https://github.com/hkwuks/TaskFlow/releases/tag/v1.1.13.** Both catalogs were pushed with the tag in one atomic push. `bash hooks/release-check .` re-run on the pushed `main` reports `STATUS: pass`.


## [1.1.12] — 2026-11-02

### Added

- **A new check reports which repository each remote names, whether this clone can push to it, and which base a pull request should target.** `git remote -v` gives names and URLs, and neither carries a role — a fork's `origin` may be the author's own fork or the upstream, and Git constrains neither. `CONTRIBUTING.md` already required the receiving repository be verified rather than inferred from a remote name; nothing produced the evidence. `hooks/remote-topology` does: per remote, one `GET /repos/{owner}/{repo}` gives the repository, whether it is a fork, its direct parent, the default branch, and whether the current credentials can push. The base is read rather than guessed — a fork targets the repository it was forked from, a non-fork targets itself — and the output ends with the two commands it exists for, `git push <remote>` and `gh pr create --head/--base`.

  It is the first script in this repository that uses the network, in a set of checks that are otherwise entirely offline, so three boundaries are asserted in the smoke suite rather than described: it is never wired into any host's event list, it writes no file and issues only `GET /repos/*`, and it always exits 0. The last one matters because `repository-check`'s `2` and `3` are verdicts about the repository, and "gh is not installed" is not one. The four ways the lookup can fail are reported apart — gh not found, not logged in, cannot reach the API, rate limit — because each calls for a different action, and they cannot be separated by exit code: an unauthenticated `gh` and an unreachable network both exit 1, measured 2026-11-02, so authentication is asked first and the response body distinguishes the rest. The timeout budget covers the whole run, so a clone with many remotes is still bounded at ten seconds.

- **A repository that has never carried a rule document can now be given one, and is asked before it is.** Measured 2026-11-02, a repository holding only a `README.md` gets `Document CONTRIBUTING.md: missing` and `Document CODE_STYLE.md: missing` from `hooks/repository-check`, while `hooks/repository-docs-context` already routes to both paths — so a new user is pointed at two files that do not exist and offered no way to create them. `hooks/templates/` now carries a default `CONTRIBUTING.md` and `CODE_STYLE.md` taken from the generic half of this repository's own: branch prefixes, commit shape, pull-request order, Markdown and shell style. The TaskFlow-specific half does not come along — no `achieved/`, no capability store, no `hooks/task` — and the suite asserts that.

  `hooks/repo-rules` splits three operations so that "written only with consent" is a property of the command rather than a habit of the caller: `show` prints the template and writes nothing, so the decision is made on the actual text; `create` installs it and refuses when the file exists, because an existing rule is somebody's decision; `check` names the file and line where an existing rule would disagree with this workflow — a rule requiring every change to go through a pull request, a commit prefix other than `<type>: `, a rule that commits straight to the main branch. Those are keyword matches, so the output says *possible* conflict and never resolves one.

- **The default-rules reminder speaks at the three moments a rule is actually needed, and nowhere else.** It rides the existing `prompt-reminder` hook rather than adding infrastructure. What decides whether it speaks is the Step the Plan is on, not the wording of the prompt — a keyword classifier over free text is wrong in both directions and would make the reminder depend on how somebody phrased a sentence. A Step titled none of the three stays silent, and a repository that already has both files hears nothing unless `check` finds a conflict.

### Changed

- **`hooks/repo-rules` refuses a path in place of a rule name.** Only `CONTRIBUTING` and `CODE_STYLE` are accepted; anything else is refused rather than joined into a path, which is what makes the command not a general-purpose file writer.

### Fixed

- **The `remote-topology` slug kept the host, and the script blamed the network for its own mistake.** It built `repos/github.com/owner/repo`, which `gh` reported as unreachable, and the failure was reported as `cannot reach the GitHub API` — the one message that sends a reader to check something unrelated.

- **The hook-inventory assertion did not cover `hooks.json` itself.** The loop ran over `hooks-*.json`, which does not match the plain name — Claude Code's own wiring, and the host this plugin is primarily loaded by. Adding a `SessionStart` entry to `hooks.json` passed the glob-only version.

- **`repo-rules check` reported nothing for all three of its rules.** `$(grep ...)` under `set -e` takes the whole function with it, and `grep` exits 1 whenever it finds nothing — the ordinary case for a rule document with no conflict. The commit-prefix rule also matched only `commit.*prefix`, missing "Use prefix X for commits", where the word comes first.

- **Two assertions in the new smoke sections could not have failed.** One fixture left each task directory behind, so `summarize-state` saw several active tasks and the hook went silent; the other used `&&` as a function's last statement, turning a correct absence into `set -e` ending the suite with no message. Both are the same shape: an assertion that silently does not run looks exactly like one that passed.

### Verification

- `bash hooks/smoke-test` — `ALL SMOKE PASSED`, three new sections: the remote-topology output and its four absence modes, `repo-rules` show/create/check, and the reminder's three trigger points plus one that must stay silent. Every case is offline: the networked check is driven by a stub `gh`, and the reminder by plans written into fixture task directories.

- Every new condition was mutated and restored byte-identically (`cmp`), each reddening its own named assertion: forcing `fork=no`, merging the "not logged in" message into "unreachable", not separating the rate limit, forcing `can_push=yes`, hardcoding the default branch, wiring the script into `hooks.json`, letting `create` overwrite, leaking `TaskFlowDocs/achieved/` into a template, ignoring the Step title in the reminder, and dropping the missing-file names from it.

- **Where this release stands on CI.** `a1cb4e7` is the last commit on `main` before the release began, and [run 41467398001](https://github.com/hkwuks/TaskFlow/actions/runs/41467398001) is green on it for `changes`, `evals`, `todo-merge-audit`, and `smoke` on `ubuntu-latest`, `macos-latest` and `windows-latest` (`release` skipped, no matching paths). The release commit differs from that commit only in the four manifests, the two README samples and this section — the version literals. The commit after it moves the two marketplace catalogs' `ref`/`sha`. Neither falls inside what `hooks/smoke-test` exercises.

- **One CI observation, recorded because it cost time.** The run before that one queued `smoke (macos-latest)` for twelve minutes and then ended `cancelled` with no steps and no runner, and `gh pr checks` rendered it as `fail` while exiting 0, because its exit code reflects the last row rather than the aggregate. No code changed; the matrix was re-run on an empty commit and passed.

### Compatibility

- **No install command changes, and no existing behaviour is altered.** Both additions are opt-in: `remote-topology` is never wired to an event and must be invoked, `repo-rules` writes only when `create` is called, and the reminder adds one line to a hook that already ran on every prompt. A repository that has both rule documents and no conflict hears nothing from it.

- **`remote-topology` is the first networked script in this repository, and it needs `gh` to say anything.** Without `gh`, without a login, without the network, or under a rate limit, it reports one `unchecked (…)` line per remote and exits 0 — it never blocks, and it never participates in `repository-check`'s status. Users who never call it are unaffected.

- **The default rule documents are a snapshot of this repository's generic rules, not a live link.** Editing `CONTRIBUTING.md` here does not update `hooks/templates/CONTRIBUTING.md`; each template names the version it came from, and a change to the generic half is a reason to re-extract rather than an automatic one.

- **`repo-rules check` matches by keyword and will both miss and misfire.** Its output says *possible* conflict for that reason, and it never modifies a file. A rule document that forbids pull requests on one line and permits them on the next is a case it cannot decide.

### Release

- **Tag `v1.1.12` names `0521a0bfe7368a9a574cff1fbc6b0c0d70d1e471`; the pin commit is `9d9701e30ed6b16e340b3046ce8eefc319935129`; the GitHub Release is https://github.com/hkwuks/TaskFlow/releases/tag/v1.1.12.** Both catalogs were pushed with the tag in one atomic push. `bash hooks/release-check .` re-run on the pushed `main` reports `STATUS: pass`.


## [1.1.11] — 2026-11-02

### Added

- **Outside lookups are recorded by URL, so any tool counts — not just the two built-ins that used to be named.** `hooks/external-evidence` matched `WebSearch` and `WebFetch` by name: a product list, which is the shape R3 of the pre-write gate forbids ("the predicate is a tool class, never a product list") and which measurably failed. On 2026-11-02, two real documentation lookups — one `WebFetch` that a `PreToolUse` hook redirected to an MCP tool, one through MCP — produced eight `invoke|mcp__…` lines in `taskflow/evidence` and **not one** line in `taskflow/external`. A task that genuinely went and looked was indistinguishable from one that never did, which is the exact failure the store exists to prevent. The predicate is now "did this event carry an absolute `http(s)` URL", scanned over the whole event — both `tool_input` and `tool_response`, because a large response is truncated mid-body while the `curl https://…` on the input side is always complete. No tool name is read, so any MCP server and any CLI a Skill runs through `Bash` (`dg`, `tvly`, `sxng`, `curl`) is covered without a code change. Merged configs that relied on the retired product list are replaced by the new predicate on every host (see **Changed**).

- **`bash hooks/task external <url> --why '<conclusion>'` records a source earned with no observable tool event.** A fact the user looked up and pasted, a host that wires no tool event, or a host whose tool names never reach the hook could not produce a `- Source:` that `approve` would accept, so those tasks could never be approved. The command appends `declared|<url> — <why>`, and `approve` reports declared sources **separately from observed ones**, because a declaration is not an observation. It is the same trust model as `unaided`: explicit, visible, auditable — rather than a fail-closed rule with no way to satisfy it.

### Changed

- **`external-evidence` runs once per batch on Claude Code instead of once per tool call.** The wiring moved from `PostToolUse` to `PostToolBatch`, which Claude Code's reference describes as firing once after every tool call in a batch resolves, with no matcher, carrying `tool_calls[]` with each entry's `tool_name`, `tool_input` and `tool_response`. One scan per batch instead of one hook process per call, and the whole batch's results arrive together. Codex CLI, CodeBuddy and Trae have no batch event, so each wires `PostToolUse` with the matcher omitted — the documented "match every tool" form. dsh is recorded as **not supported** rather than unwired: its bridge reports lowercase tool names with no translation and offers no batch event to fall back on.

- **Loopback URLs are not outside facts.** `dg` answers from a local SearXNG on `localhost:8888`, so `http://localhost:…`, `127.0.0.1`, `[::1]` and `0.0.0.0` are filtered out of the record. Private ranges are deliberately kept: an intranet documentation site is a legitimate source and v1 of the external-facts task already settled that.

- **The workflow now says searching is allowed.** The three pause points asked only *whether* a conclusion rested on something outside the repository, and never said what to do when the answer was yes — a workflow that repeatedly asks whether a conclusion is justified from inside the repository reads as a reason not to look. Each pause point in `skills/taskflow/SKILL.md` now names the permission, and `hooks/prompt-reminder` carries the same sentence per prompt, which is the only cover the stretch between the pause points has.

- **`CONTRIBUTING.md` states the host rule for capabilities, not hooks.** "A capability that a host can carry lands on every declared host, or it says why not" replaces a rule about hooks alone, and names `runtime.md` as where each host's standing is written. The not-wired / not-supported distinction is unchanged, and `hooks/external-evidence`'s own rewiring is the worked example.

### Fixed

- **`RELEASE.md` now writes down the release format it had been leaving to memory.** Tag names were always `vX.Y.Z`, but the annotated tag subject and the GitHub Release title split two ways: every `1.0.x` says `TaskFlow v1.0.9` and every `1.1.x` says `TaskFlow 1.1.10`. Nothing was ever pinned, so nothing could catch the drift. The tag subject and release title are now both `TaskFlow X.Y.Z` (the eleven-member majority and the most recent), the release body opens with `TaskFlow X.Y.Z — YYYY-MM-DD`, and the four `v1.0.x` titles are left alone: a tag is immutable and moving one needs owner authorization.

### Known limitations

- **A URL read from a repository file counts as an outside fact.** `Read`ing a Plan that quotes `https://docs.claude.com/…` records that URL. The union can only over-record, never under-record, and filtering it would mean a `git grep` per URL — the cost this design exists to avoid. The upgrade path is to start recording the tool name and exclude `Read`/`Grep`/`Glob` in `approve`, if measurement ever shows the noise matters.
- **`PostToolBatch`'s delivered shape is documented, not measured.** The first real session to write a line into `taskflow/external` is where it gets checked; `runtime.md` says so and moves to *measured* when one has.
- **CodeBuddy and Trae have `tool_input` confirmed but not `tool_response`.** If the field is absent there, the recorder still sees URLs in arguments and misses ones that appear only in results.

## [1.1.10] — 2026-11-01

### Added

- **A task's outside lookups are now recorded, and a claim to have made one is checked against the record.** `hooks/external-evidence` (`PostToolUse` on `WebSearch`/`WebFetch`) appends one `search|<query>` or `fetch|<url>` line to `<absolute-git-dir>/taskflow/external`. That store is deliberately not `taskflow/evidence`: the gate releases a stage only from `Skill`/`Agent|Task`/`mcp__*`, and a built-in tool must not be able to satisfy it — 2026-09-27's R12, unchanged. So the two predicates live in two files with two consumers, and the smoke suite asserts the separation by requiring that a task holding real lookups and no invocation is still refused for the missing stage. `task approve` then reads the external store for the opposite purpose: a `prd.md` answering `- Depends on external facts: yes` has to have every `- Source:` backed by a recorded lookup. Without that, the section is a form filled in from memory — and `achieved/2026-09-08-runtime-hooks` is the case in point, naming Anthropic's hooks reference and Codex's hooks guide in prose with no URL and no date, in a repository that has no way to tell whether either was opened.

- **The question "does this rest on something outside the repository" is now asked at the three points where the answer can change.** `skills/taskflow/SKILL.md` puts it before Phase 1 converges, again at the Phase 3 spec decision — where defining an interface or a compatibility boundary is exactly when "only our own code" stops being true — and once more before the Plan is approved, against Steps that did not exist when the answer was first given. This is the half the field alone does not supply: every source this workflow points an Agent at is inside the repository, so nothing prompted the question, and a `no` written by default is indistinguishable from one reached by thinking. The `inspect` enumeration at `SKILL.md:54` is deliberately **not** extended — its seven listed sources are "open the repository and look", and adding a judgement question to that list would dress a decision up as an inspection. The smoke suite counts them to keep a ninth from being added quietly.

- **A `no` has to point at where the work is settled, not describe it.** `- Why not:` must contain a backticked path or a `path:line`; "this is an internal change" is refused, because it is the sentence an unexamined `no` produces. The path is not resolved — a Plan may predate a move — so the check requires a pointer without claiming the target is still there.

- **A `prd.md` now has to say whether its task's conclusions depend on a fact from outside this repository, and name what it found when they do.** `hooks/task approve` reads a new `## External Facts` section and refuses four shapes: no answer, an answer that is neither `no` nor `yes`, `no` without a `- Why not:` line, and `yes` without at least one `- Source:` carrying an absolute `http(s)` URL and a `- What it settled:` line naming the conclusion that source changed. Measured 2026-10-31 across 94 archived tasks, `## Reference Pointers` holds **382 bullets and not one is a URL**, 3 of 94 tasks have a `reference/` directory, and the only four third-party URLs in the whole archive sit in a single task. That number cannot prove TaskFlow suppresses search — most work here is internal and should cite nothing — which is why the rule records the judgement instead of counting the searches. `hooks/task promote` writes the section unanswered on purpose, so a new task is refused until someone answers it.

- **Codex CLI now has the pre-write gate, which it never had.** `hooks/hooks-codex.json` wired only `SessionStart` and `UserPromptSubmit`, so on a Codex TaskFlow run had no gate, no evidence capture, and one reminder line per prompt — the flow was guidance there, not a lifecycle. `runtime.md` recorded this as a limitation of the host. It was not: Codex's own hooks documentation (read 2026-10-29) documents `PreToolUse` firing on `apply_patch`, `hookSpecificOutput.permissionDecision: "deny"`, and `additionalContext` on both tool events. The wiring now carries `PreToolUse` with matcher `apply_patch`, and the gate learned the shape that host sends.

- **`capability-gate` reads a patch as well as a path.** Codex reports an edit as `tool_input.command` holding the patch text, with no `file_path` field at all, so the gate previously saw no input and exited 0 on every write. It now parses the four directives that name a target — `*** Update File:`, `*** Add File:`, `*** Delete File:`, `*** Move to:` — normalizes and joins each path exactly as it does `file_path`, and applies the same base/stage/task-directory rule to each. A move is `Update File: <old>` plus `Move to: <new>`, so both ends are judged: the document really does leave one task and arrive at another, and reading only the destination leaves the departure unchecked. One patch naming several files is judged path by path, and any refusal ends the run, so a patch is all-or-nothing exactly as the host applies it. A patch that is non-empty but carries no recognizable directive is **refused**, because a gate that cannot read its host must not report success; an empty command is the one exception, since no edit happened. `hooks/task`'s approval decision moved to a new `hooks/approval-check` so the gate and `completion-gate` share one implementation rather than two.

### Changed

- **`capability-gate` refuses a write whose approval names a different Task version, and allows every other write.** It never read `## Approval` at all. The obvious rule — refuse unapproved writes — is wrong, and would have deadlocked every new task: approval is the permit to *start work*, and every `prd.md` is written before its own approval by construction. So the gate asks the narrow question it can justify: an approval exists and names a version that is not the current one, which is a nod given to text that has since been rewritten. `pending` and an empty value both mean "nothing approved yet" and are allowed. Checked ahead of the released-stage shortcut, because a version bump is exactly when the second edit arrives and skipping it would make the check unreachable.

- **`completion-gate` refuses a Step that carries two `- Status:` lines instead of reading the last one.** The comment that stood there argued reading the last is "the reading a person makes", on the grounds that `task progress` replaces a line rather than appending one, so a second line must be a hand edit. That is sound about how the second line got there and silent about what it means: the two lines state different statuses, and which is intended is not a question a file reader can answer. Measured 2026-10-30 — `done` followed by `pending` archived. The refusal names the Step.

### Fixed

- **`hooks/release-check` now reads the `$schema` a manifest declares, which nothing had ever inspected.** Two manifests point at a JSON Schema (`.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`) and measured 2026-10-29 **both of those URLs resolved to 404**: each `301`ed to `www.anthropic.com/...` and stopped there. The assertion therefore judges only what the repository can decide by itself: a declared `$schema` must carry a non-empty value, must be an absolute `https` URL, may appear once per file (a duplicate key's winner is parser-dependent), and the set of files declaring one is pinned so adding or removing a declaration is a visible event rather than a silent edit. **Reachability is deliberately not checked**: every other check in this file is offline, and a `curl` here would redden on a DNS blip while still being wrong the moment the remote moved - which is exactly how these two went unnoticed. The pin is enforced only once something declares, so a repository that has not adopted `$schema` is not told it dropped one it never had.

- **Both `$schema` declarations now point at a schema that exists.** The 2026-10-29 audit that added the assertion above also probed six candidate replacements and found none, so it deliberately left the two 404 URLs in place: substituting a guessed address would make the assertion pass while still pointing at the wrong thing, which is worse than a known-bad pointer because the failure has been disguised as success. That reasoning held only while no real schema existed. Claude Code's manifests are now generated from its own Zod definitions and published at `json.schemastore.org`, so the pair is a measured swap rather than a guess: `claude-code-plugin-manifest.json` and `claude-code-marketplace.json` both answer `200` with a draft-07 schema, and the two manifests in this repository validate against them unchanged under `jsonschema`. Measured 2026-11-01.
- **`hooks/smoke-test` covers the new assertion, in the section that already drives `release-check` from a fixture.** It has to live there rather than only in the check itself: `hooks/*` is in the smoke path set, while the `release` job runs only when a manifest, `CHANGELOG.md` or a README changes - so a change to `release-check` alone would never execute it in CI. Verified by mutation: removing the empty-value branch, the `https` test, the duplicate count, and the pin each reddens its own named case, and restoring the file byte-identically returns the suite to `ALL SMOKE PASSED`.
- **A Step counts as closed only when it says `- Status: done`, so a word the gate did not know can no longer archive a Plan that is not finished.** `hooks/completion-gate` read the field as a blacklist — `pending`, `in_progress`, `blocked` were named and everything else was finished — so the word `completed`, a misspelling, an empty value, and a Step with no `- Status:` line at all all passed. Measured 2026-10-27 by driving the gate directly: `completed`, `complted`, `skipped`, `wip`, `DONE`, an empty value and a missing line each returned exit 0 and "finished". `hooks/task progress` has only ever accepted `pending|in_progress|done|blocked`, so those spellings could not have been written by the tool — they are the result of hand edits made precisely because the two sides disagreed. Closed is now a whitelist of one word, and it is the same word the writer accepts. The block is located by its `### Step <number>` heading anywhere in the Plan rather than only under `## Steps`, because that is how `task progress` finds the block it edits; a reader that skipped the other sections would see a different set of Steps than the writer changes. **Knowingly still open, and pinned by an assertion so it stays a decision**: a Plan with no `### Step` block at all is not refused, because "must a Plan have Steps" is a separate rule this change does not make.
- **The Windows smoke suite no longer stops dead when its stdin is open and silent.** `hooks/smoke-test-windows.ps1` called `run-hook.cmd session-start` with no stdin of its own, so the hook inherited the runner's — and `session-start` reads its event with `cat`. From a terminal that read never reaches EOF, so the suite printed `WINDOWS LAUNCHER ARGS PASSED` and then hung indefinitely; a red assertion reached a person as an unexplained freeze rather than a message. The cause is the inherited stdin, not the throw the report named: probing with `throw` at eight positions, every one before that call printed and exited 1 in under 14s, while every one after it hung — the boundary is exactly `Invoke-SessionStart 'pr'`. The bash suite already carried this lesson for its own `session-start` call (`hooks/smoke-test`, `< /dev/null`); the PowerShell one is now given an empty event the same way, through `cmd /c "... < nul"` rather than `'' |`. **An empty PowerShell string is not an empty stdin** — it is encoded and written as a line, and which line depends on `$OutputEncoding`: measured 0x0d 0x0a on the author's machine and a BOM on the CI runner, where `session-start` rejected it as invalid JSON and the suite failed ([run 40712165629](https://github.com/hkwuks/TaskFlow/actions/runs/40712165629)). A redirection is zero bytes on every host. Measured 2026-10-28: before, still silent at 180s and killed; after, four `PASSED` banners in 27s. **CI could never have caught it** — a runner's stdin is empty, so `cat` sees EOF at once and every windows-latest job has been green regardless.
- **The Windows suite now checks this itself, by re-running with an inherited open stdin and failing if it does not finish.** The check has to live there rather than in `hooks/smoke-test`, because that suite does not run on the Windows runner at all — the workflow gates it on `runner.os != 'Windows'` — so an assertion written there is skipped by every CI job, and the one platform that can reproduce the defect is the one platform that never executes the check. `hooks/smoke-test-windows.ps1` is the only TaskFlow check a Windows runner runs, which makes it the only place this can be caught automatically. It spawns itself with `RedirectStandardInput` set and never written: a pipe that is open and silent, the shape a terminal gives a command a person typed and the shape CI does not have. `TASKFLOW_STDIN_SELFCHECK` bounds the recursion to one child. Verified by mutation: with the `session-start` call reverted to inheriting, the child is killed at the 90s deadline and the suite fails naming the read; with `< nul` in place it exits 0 in about 28s, and the whole suite takes 51s.
- **`hooks/smoke-test-windows.ps1` must stay 7-bit ASCII, and now asserts it.** Windows PowerShell 5.1 reads a `.ps1` with no BOM using the system ANSI code page rather than UTF-8, so a literal non-ASCII character is decoded into bytes the parser does not expect: measured 2026-10-28, an em dash in a `throw` message arrived as three UTF-8 bytes, the third swallowed the closing quote, and the whole file failed to parse with "The string is missing the terminator" ([run 40717070366](https://github.com/hkwuks/TaskFlow/actions/runs/40717070366)) -- after the suite had passed on Linux and macOS, which read the same bytes as UTF-8. The file was already ASCII-only for this reason and builds its Chinese fixtures from `[char]` codes; the rule was known and unenforced. The first thing the suite does now is read itself and refuse to run if any non-ASCII character is present, naming the line and code point. Verified by mutation: injecting one em dash makes it fail at the guard.
- **The same inherited stdin reached one more `session-start` call, in `hooks/smoke-test` itself.** Its `== Windows launcher finds Git Bash ==` section ran `cmd.exe //d //c ... session-start` with no stdin, so it had the identical failure mode: measured 2026-10-28, it never returned against a held-open stdin and returned at once with `< /dev/null`. Given the empty stdin it now has, the same way and for the same reason.


### Verification

- `bash hooks/smoke-test` — `ALL SMOKE PASSED`, including 11 new `apply_patch` assertions (four directives, a move whose destination is named only by `Move to:`, a multi-file patch, an unparsable patch, an empty command, a path containing a space, a CRLF patch, and a refused patch leaving the store untouched), 5 for the stale-approval rule, 7 for the duplicate-`Status` rule, and a Codex wiring assertion that reads the command out of the JSON, substitutes `${PLUGIN_ROOT}`, and feeds it a real patch rather than merely grepping the file.

- **Four ways the patch gate allowed writes it was built to refuse, each found by driving real events rather than by reading the code.** A suite that is green is green about the paths its fixtures take, and none of these were among them. (1) `set -- $patch_paths` expanded unquoted, so a path containing a space split into two paths that were each judged and each allowed. (2) The extracted path kept its trailing `\r` from a CRLF patch — routine on Windows, the host this wiring exists for — so `base` read `plan.md\r`, matched no stage, and the gate returned 0. (3) Releases were written as each path was judged, so a patch naming two documents could release the first, be refused on the second, and leave a spent evidence line behind a write the host never applied — after which that document passed with no record. (4) `consumed` was recomputed per path, so two releases in one patch both claimed sequence 1.

  The last two are one defect: deciding and writing were interleaved. Releases are now queued and written once, after every path has been judged, so a refusal part way through leaves the store exactly as it was — measured: a refused two-path patch does not create `released` at all, and an allowed one writes sequences 1 and 2.

- Every new condition was mutated and restored byte-identically (`diff -q`), each reddening its own named assertion: judging only the first path of a patch reddens `multi-file`; deleting the `Move to:` arm reddens `move-destination-only` — a case added because the first version of the `move` assertion passed with that arm gone, relying on the `Update File:` line by accident; removing the `\r` strip reddens the CRLF case; restoring the unquoted split reddens the space case; writing releases immediately reddens the atomicity case; requiring a dated `progress` line reddens the hand-written half of the A15 pair; and removing the `PreToolUse` wiring reddens the Codex assertion. For the two `$schema` changes, deleting the empty-value branch, the `https` test, the duplicate count and the declaration pin each reddens its own named case, and reverting the pin lookup to "the newest commit that touched a catalog" reddens the post-pin case added with it.

- **Where this release stands on CI.** `0c5a9dd` is the last commit on `main` before the release began, and [run 41315450478](https://github.com/hkwuks/TaskFlow/actions/runs/41315450478) is green on it for `changes`, `release`, `todo-merge-audit`, and `smoke` on `ubuntu-latest`, `macos-latest` and `windows-latest` (`evals` skipped, no matching paths). The release commit differs from that commit only in the four manifests, the two README samples and this section — the version literals. The commit after it moves the two marketplace catalogs' `ref`/`sha`. Neither falls inside what `hooks/smoke-test` exercises, so the suite was not re-run for the release itself; the local run recorded above was made at `88521fe` and CI covers that code on all three hosts.

- `hooks/completion-gate` gives the same verdict, message included, on all 93 archived Plans before and after the approval decision moved out — 19 refused, 74 passed, 0 disagreements. `hooks/capability-gate`'s `file_path` path was compared against its previous self over 11 event shapes (write, edit, non-TaskFlow path, other tool, missing path, invalid JSON, wrong event, archived task, evidence store, relative path, Windows backslashes) and matched byte for byte.

### Compatibility

- **`task approve` now refuses a `prd.md` with no answered `## External Facts`, and that is the one thing an in-flight task has to satisfy before it can be approved.** `hooks/task promote` writes the section unanswered on purpose, so a new task is refused until someone answers it; a task promoted before this release has no section at all, and answers it by adding the two lines. The question is `- Depends on external facts: no` plus a `- Why not:` naming a backticked path or a `path:line`, or `yes` plus one `- Source:` absolute `http(s)` URL and a `- What it settled:` line per source. Nothing re-validates `achieved/`: `approve` does not run there.
- **`capability-gate` now refuses a write whose `## Approval` names a Task version other than the current one.** `pending` and an empty value both mean "nothing approved yet" and are allowed, so a task that has not been approved is unaffected; a task whose documents were rewritten after approval has to be approved again, which is the point.
- **`completion-gate` now reads a closed Step as `- Status: done` and nothing else.** `completed`, `DONE`, a misspelling, an empty value, and a missing line were all accepted before, because the check was a blacklist of three words. Five archived Plans read as unfinished under the new rule and are not rewritten — see above.
- **Codex CLI gains a gate where it had none, so a Codex task is now held to the same pre-write rule as Claude Code.** No install command changes: `hooks/hooks-codex.json` already ships, and the new `PreToolUse` entry is in it.
- **The external-lookup record is additive and releases nothing.** `hooks/external-evidence` writes `<absolute-git-dir>/taskflow/external`; `taskflow/evidence` is untouched, `WebSearch`/`WebFetch` still cannot satisfy a stage, and a host that never wires the hook behaves exactly as before — the `yes` branch of `## External Facts` is the only thing that reads it, and it can only refuse an unbacked claim, never allow one.
- **`released` rows written before 1.1.9 still do not release anything, and this release does not change that.** 1.1.9 deliberately stopped matching five-field rows because the task that wrote one is recorded nowhere. The worktree these changes were made in held three such rows, written by the installed 1.1.8 plugin before the checkout's own code was in use; they were rewritten by hand to six fields with the task name, which was sound there because exactly one task had ever run in that worktree. That is a one-off repair of a store, not a migration path — nothing in the shipped code reads a five-field row, and a store without one needs no action.
- **Five archived Plans read as unfinished under the new rule, and are not rewritten.** `achieved/` is read-only in place, so nothing here changes them and no task is blocked by them. They are: `2026-09-07-repository-standards-and-doc-root` (three Steps say `done (v1)`), `2026-10-11-gate-host-coverage` (four say `completed`), `2026-09-08-token-efficiency` and `2026-09-14-personal-docs-git-boundary` (their Steps still say `pending` while the Plan header says `completed` — the same disagreement running the other way), and `2026-10-22-taskflow-drift-guard`, whose `## Verification / Review` section reuses `### Step 1` as an ordinary subheading for a table. Recorded rather than repaired: editing history so it passes a check that no longer applies to it would make the record say something untrue. Only two of the five change verdict when the real gate is run over all 91 — the other three were already refused on `main` for reasons that have nothing to do with Steps, so this release does not newly refuse them.

### Release

- **Tag `v1.1.10` names `e53fad4f76c2afc0449eb4d3ec599e508ea35d5d`; the pin commit is `373b3fbe27f4290a5dc592956f3f74f3650c4879`; the GitHub Release is https://github.com/hkwuks/TaskFlow/releases/tag/v1.1.10.** Both catalogs were pushed with the tag in one atomic push. `bash hooks/release-check .` re-run on the pushed `main` reports `STATUS: pass`.

## [1.1.9] — 2026-10-26

### Added

- **`hooks/task recover` repairs a capability store instead of requiring it to be thrown away.** `consumed` is the highest sequence in `released` and the queue length is counted in `evidence`, so a store whose evidence was truncated or deleted reads as further along than it is: the gate denies every stage, `unaided` refuses to widen the gap, and `approve` now refuses too. The only recovery was `rm -rf` on the whole store, which discarded every release whose record still existed along with the ones that had none. The repair is arithmetic rather than reconstruction — a release at a sequence past the end of `evidence` points at a record that is gone, and that is the only kind identifiable without guessing — so `recover` drops exactly those rows, keeps the rest, and appends what it dropped to `released.discarded`. It never adds a release and accepts no argument naming rows, because a command that could write a release would be a way to edit the ledger. A healthy store is a read-only no-op: nothing is written and no discard file appears.

### Fixed

- **A release record now names the task that earned it, so two tasks at the same version no longer share one.** `released` was keyed on `(version, stage)` alone. Two tasks at the same `> Task version:` in one store — which happens whenever a second task starts in a worktree an earlier one used, and the store lives in the worktree's git dir — therefore meant the second task's stage was satisfied by the first task's row: the gate allowed the write, wrote no line, and spent no evidence. Measured 2026-10-26: task A released `PRD` at `v1`, task B (also `v1`) wrote `prd.md` and the gate allowed it while `released` stayed at one row and `evidence` still held an unspent record. A row is now `<task>|<version>|<stage>|<seq>|<kind>|<capability>`, and the gate's skip, `unaided`'s idempotence, and `approve`'s reconciliation and invoke pool all key on the task name as well. `consumed` deliberately still reads both line shapes — it answers "how much of the queue is spent", which has nothing to do with which task spent it — so upgrading does not turn old sequences back into unspent ones and release evidence a second time.
- **`hooks/task approve` accepts any of a stage's `- [Stage]` lines, not only the first.** The section is specified as a report of what happened, and one phase can invoke more than once; reading only the first line refused an honest report because the recorded name happened to be on the second one. Measured 2026-10-26 on a Plan with two `- [Plan]` lines, the recorded capability on the second: `stage [Plan] does not name a capability invoked in this Task version`. Every line is now considered, and the four distinct refusals — invocation-shaped over an unaided record, a missing `considered:`, a mismatched class, and a name no invocation produced — keep their own wording, because the fix differs for each.
- **`hooks/task approve` refuses a capability store whose releases outrun its evidence.** It reconciled each stage against `released` by `(version, stage)` alone, so a release whose sequence pointed at a record that no longer existed still counted. Measured 2026-10-25: with `released` at seq 4 against 3 evidence lines, `approve` wrote `approve OK (user, v1)`; deleting that one row made the same document fail with "stage [Test] was never released by the pre-write gate". Whether a task could be approved therefore depended on damage to the store. The check runs before any Approval field is written, uses the same sequence arithmetic the gate and `unaided` use, and names `recover` as the repair.
- **The gate's out-of-step denial names `recover` alongside the two recoveries it already listed.** The wording said "two ways forward" and both of them had a cost: producing the missing records spends calls, and deleting the store discards the releases. The repair it now names first keeps every backed release and re-declares only the stages it had to discard. No condition in the gate changed.
- **The eight `sessions.md` copies that were already tracked are out of the repository.** 1.1.8 made `sessions.md` and `personal.md` clone-local by writing an exclude rule into each clone's `.git/info/exclude`, and the rule works: measured 2026-10-25, a task directory holding both `prd.md` and `sessions.md` stages only `prd.md`. But a rule applies to untracked paths, so the copies already in the index kept travelling — stale on every other clone, and visible in `git status` as somebody else's session record. All eight predate the rule (the last was added 2026-10-24, one day before it landed), none was force-added, and all eight are under `achieved/`. They are removed from the index and kept on disk unchanged; history is not rewritten. **The one way this can lose work**: a clone that had edited one of those copies sees a deletion and an ignored untracked file, so its edits do not surface as a conflict. Nothing in this repository edited them after archiving, but another clone is not something this repository can check.

### Compatibility

- **One deliberate break: a `released` row written before this version no longer releases anything.** Those rows are five fields and record no task, and the task that wrote one cannot be inferred — the guess "whichever task is active now" is the mistake this change removes, and it was measured wrong on 2026-10-26 (`unaided` named a different task's directory). So they are not migrated, not guessed at, and no compatibility layer makes them work: they are reported as belonging to no task, with the one-time clear (`rm -rf <absolute-git-dir>/taskflow`) named in the refusal, and a task that has one is unblocked by declaring its stages again or re-running the phase. Their sequences are still counted, so nothing is double-spent. A row whose field count is neither five nor six is damage rather than an old format and is refused as such. On a fresh worktree there is no store, and this break never comes up — the repository's own base checkout has none.
- **No install command changes, no rename, and no hook gains an interpreter dependency.** The four manifests keep their shape, every `hooks-*.json` wiring file is untouched, and the new code is `git`, `awk`, `sed`, `grep`, `tr` and POSIX shell builtins.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `bash hooks/repository-check .` — `STATUS: pass`, `Orphan task directories: none`, `Stale task worktrees: none`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally for the release commit, and recorded as skipped**, per the CI-first policy in `CONTRIBUTING.md` and `RELEASE.md`. The release commit's difference from `617a9d4` — the last commit on `main` before this release began, CI run [`40345109849`](https://github.com/hkwuks/TaskFlow/actions/runs/40345109849), 7/7 `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads: no `$repo/README`, `$repo/CHANGELOG`, `$repo/package.json` or `$repo/.*-plugin` path appears in `hooks/smoke-test`, and its release-surface coverage builds its own manifests and catalogs in a fixture rather than reading the shipped ones. The commit after it moves only the two marketplace catalogs, which `tools/workflow-affected` also does not put in the `smoke` set.
- The suite ran on all three hosts for every change this release ships: PR #100 run [`40323868240`](https://github.com/hkwuks/TaskFlow/actions/runs/40323868240) at `799383a`, PR #99 run [`40325794821`](https://github.com/hkwuks/TaskFlow/actions/runs/40325794821) at `4ba4746`, PR #101 run [`40344625760`](https://github.com/hkwuks/TaskFlow/actions/runs/40344625760) at `65df8a6` — all `success`, seven jobs each. The merge commit for #101 was re-run as [`40345109849`](https://github.com/hkwuks/TaskFlow/actions/runs/40345109849) on `main`. The suite grew from 95 sections at `v1.1.8` to 98 here.
- Each change carries its own local evidence in the Task Plan that landed with it (`TaskFlowDocs/achieved/2026-10-25-capability-store-recover/plan.md`, `achieved/2026-10-26-capability-task-identity/plan.md`). The task-identity Plan records eight mutations, each reddening a named assertion, and — the reason they are worth reading — what they did **not** prove: `approve`'s invoke pool being per task is implied by the record lookup refusing first, not observed on its own.

### Known limitations

- **`unaided` still picks the active task by scanning for the first directory with a `plan.md`**, not the task the current directory belongs to. This release makes its output and its write carry the name it actually selected; it does not change the selection. `hooks/task:1140-1145`, recorded as a follow-up in `achieved/2026-10-26-capability-task-identity/plan.md`.
- **A throw in `hooks/smoke-test-windows.ps1` past its launcher section hangs the suite instead of failing it** — measured at 100–500 seconds of silence locally, on `main` as well, so this release neither caused nor fixed it. A red Windows assertion therefore reaches CI as a `smoke (windows-latest)` timeout with no message. Recorded as `TF-20261025-645ef4`.
- **The pre-write gate's concept-class table is a hand-copied subset of the phase table**, and no assertion compares the two: the gate's PRD class omits `divergent exploration`, which the phase table names and `hooks/task unaided` accepts. `TF-20261009-8abbd6` owns that half.

## [1.1.8] — 2026-10-25

### Added

- **Writing the tests is a recorded stage, and `hooks/task unaided` accepts `Test` as a fourth stage.** The phase table has named `testing strategy and code review` for as long as it has existed, and nothing carried it: the pre-write gate releases `prd.md`/`spec.md`/`plan.md` on their first body write, `unaided` accepted those three names only, and `approve` asked about those three only. Measured 2026-10-24: 77 of 85 archived Plans ran tests and none recorded the phase. `Test` is now required of every task — there is no test document whose existence could decide it, and inferring one from a Step's wording would be a second standard for what counts — so a task that wrote no tests declares that in one line.
- **A `Test` declaration spends a standing evidence record instead of writing its own.** Every other stage is released by the gate, which consumes the evidence queue when it sees a document's first write; a stage whose artifact is many files across several Steps has no such moment. `hooks/task unaided Test` therefore does what the gate would have done: if the evidence file holds an unreleased line it spends that line and records an invocation naming it, otherwise it records an unaided declaration. **The kind follows the queue, not the caller** — a declaration decides which concept class applied and can never assert that a call happened. It prints which of the two it wrote, because the `[Test]` line has to agree with the record and the release store is not a file anyone is meant to read.
- **A Plan can declare material that must come back while the task runs, and `hooks/prompt-reminder` prints it every prompt.** The routed document list is produced at SessionStart and injected once, so in a long implementation the Agent works from whatever it read at the beginning — and `## Reference Pointers` listed what had been consulted without anything bringing it back. A bullet written `- [Reinforce] \`path\` — reason` inside that section is now a declaration: the hook prints the paths on one line between the in-flight task line and the classification question, in Plan order and once per path. Admission needs the marker, a backticked path, the `—` separator and a non-empty reason; a line missing any of them is dropped rather than parsed as far as it goes, because a malformed bullet reported as a pointer says a document is missing when the bullet is what is wrong. The path has to be a POSIX repository-relative one and is trimmed first: a leading `/` or `~`, a backslash, a colon, or any `..` segment is dropped, since the hook cannot resolve it and an unresolvable entry would be a claim rather than a fact. Fenced blocks are skipped, because the Plan outline in `artifacts.md` is itself fenced and contains the heading verbatim.
- **A reinforce pointer whose path no longer resolves prints as `MISSING:` instead of disappearing.** Material going missing is the failure the list exists to surface, so filtering it would make the reminder quietest exactly when it had most to say. The shape follows the index's existing treatment of a missing catalog entry rather than inventing a second vocabulary.
- **The suite asserts the reinforce line's admission rule, its position and ordering, and the output that preceded it.** Sixteen cases, including every shape a review measured printing as a `MISSING` document rather than being dropped — a trailing `..` segment, a Windows drive path, a UNC share, a scheme with no `//`, an untrimmed path, a whitespace-only path, a reason carrying a backtick, and an example inside a fenced block.
- **The suite now checks that the two documents inventorying `hooks/` still match the directory.** `hooks/README.md`'s tree and `runtime.md`'s §Folder layout are both prose listings of the same 29 entries, and neither was checked against `ls hooks/` — so both had drifted silently. Measured 2026-10-24: the README tree was missing `repository-check`, and `runtime.md` named neither it nor `release-version`; both are documented in `RELEASE.md`, so the knowledge existed and simply was not in the file each reader is routed to. The assertion compares both directions — a file nobody lists, and a listing naming no file — and only names, not descriptions, because a line can name a script and still describe it wrongly.
- **TaskFlow's clone-local files are excluded from `git status` by the plugin, without the user editing `.gitignore`.** `TaskFlowDocs/repository-docs/personal.md` (a personal rule, never team policy) and `sessions.md` (a session id, a working directory, `Session availability: local-only`) were both documented as never committed, and nothing made that true outside this repository: the `.gitignore` rule that happens to cover `personal.md` is there for `index.md`'s sake, and eight `sessions.md` copies had been committed before anyone noticed. `hooks/install-git-hygiene` now writes `TaskFlowDocs/repository-docs/personal.md` and `TaskFlowDocs/**/sessions.md` into the clone's own `.git/info/exclude`, which is the per-clone place for a per-clone rule — a tracked `.gitignore` line would have changed every clone's view, including a clone that does want to commit those paths. The rule hides only untracked paths: Git applies no ignore rule to a tracked one, so a copy forced in once keeps showing in `git status` rather than going quietly stale. Those eight copies stay tracked until `TF-20261025-24d06c` clears them.
- **An achieved task's root Task version must have an `old/vN/` for every version below it.** This is the half absorbed from `TF-20261008-4d37b2`. `hooks/version` writes `old/vN/` before bumping to `vN+1`, so a gap means a superseded version was overwritten in place and the recovery procedure has nothing to restore. Measured 2026-10-24: all 83 achieved tasks, 0 gaps — a regression guard rather than a repair.

### Fixed

- **The pre-write gate no longer reports a broken capability store as a spent invocation.** `consumed` is the highest sequence in `released` and the queue length is counted in `evidence`, so a store whose evidence was truncated or deleted reads as further along than it is. The gate reported that as "the most recent invocation was already spent by an earlier document" — a false statement, since the sequences it counted as spent had no record behind them, and a remedy that cannot work, since no single invocation closes a gap of five. Measured 2026-10-25 with `released` at seq 5 and an empty `evidence`. It now names the two numbers, the size of the gap, and both recoveries with their costs: produce the missing records, after which the gate releases again and every release already written survives, or delete the store and declare each stage again, which discards them. The two sound states — a queue already spent, and a store with nothing banked — keep their wording byte for byte, and the gate's release condition is unchanged.
- **`hooks/task unaided` refuses a capability store whose `evidence` is already behind `released`, instead of writing into it.** Both writers take the next sequence from `released` alone, so a store whose evidence file was deleted or truncated reads as further along than the queue actually is; every declaration then widened the gap, and the gate denies every stage from that point on with nothing that can close it. Measured: `released` at seq 3 with no `evidence` file, one `unaided` call, `released` at seq 4 against 1 evidence line. The declaration now fails and prints both numbers; the records cannot be rebuilt, so the message names the recovery — delete `<absolute-git-dir>/taskflow` and declare each stage again.
- **`hooks/smoke-test` no longer blocks on its own stdin.** Two cases run `session-start` without feeding it an event, and `session-start` reads its event from stdin by contract — so inheriting the suite's stdin made the read wait for whoever ran it. Measured 2026-10-25: `bash hooks/smoke-test` from an interactive shell stopped after the first `session-start` case for more than 145 seconds, and under a runner that holds the pipe it hangs indefinitely. Both now redirect `< /dev/null`; they mean "no event", not "read the caller's terminal".
- **`hooks/README.md` and `runtime.md` name `repository-check` and `release-version`, and say where their procedure lives.** Both are release-procedure commands rather than lifecycle ones, which is why they were left out of the lifecycle tables — but `runtime.md` is also where a reader is routed for the `hooks/` layout, so leaving them unmentioned made two existing commands invisible from the one file that describes the directory.
- **`hooks/completion-gate` is the one rule for "approved and finished", and both entry points into `achieved/` ask it.** Four commands need this answer and three of them answered it separately. `hooks/archive` checked nothing but the two `> Status: completed` lines; `hooks/task complete` checked three conditions; `task state in_progress` and `task progress` checked the approval half. The copies had begun to disagree, and the two entry points did not defend the same thing. Measured 2026-10-22: with the `## Approval` block emptied, two Steps left `pending` and an unchecked item in the Plan, hand-editing the two `> Status:` lines and running `archive` printed `archive OK` and exited `0`. The rule now lives in one file, called the way `hooks/archive` already calls `task-id`, and `archive` reaches it before the directory moves, so a refusal leaves the task active, the Todo unchanged and `achieved/` without it. Seventeen of 82 archived Plans fail the rule and stay untouched — they predate it and are read-only history; the gate never runs on them.
- **A `printf | grep -q` test disabled itself on any Plan larger than the pipe buffer.** `hooks/task complete` read the Plan into a variable and tested it through a pipe under `set -o pipefail`: `grep -q` exits on the first match, `printf` takes SIGPIPE and dies with 141, and `pipefail` reports the whole pipeline as failed — so the guard was skipped. Measured on the pre-existing code, a 111 KB Plan with an unchecked item first in the file was archived **15 times out of 15**, and the same shape falsely refused a genuinely approved 39 KB `## Approval` block **16 times out of 200**. `completion-gate` reads the Plan as a file in a single `awk`, which is exact at any size. The suite had passed with the defect present, so both sizes now have fixtures.

### Changed

- **`hooks/install-merge-driver` is now `hooks/install-git-hygiene`, and it writes one more thing.** The name stopped describing the file once it also wrote the two exclude rules, and a second hook writing into the same `.git/info/` would have made "which one sets my exclude" a question. It now writes the Todo merge driver, the `merge=taskflow-todo` attribute, and both exclude rules, in that order, stopping at the first failure as before. Anyone with `hooks/install-merge-driver` in a script or a local note has to rename it; the file no longer exists under the old name, deliberately, rather than shipping an alias that would keep two names alive.
- **`task approve` now requires a `[Test]` stage line, and refuses a Plan without one.** This is a deliberate break, not a compatibility gap: leaving the stage optional is what let it go unrecorded for 85 tasks. The refusal names the one command that supplies it, `bash hooks/task unaided Test --considered 'testing strategy'`, so an in-flight task is one line from unblocking. Existing tasks are not backfilled — `achieved/` is read-only history and `approve` never runs on it.
- **Phase 7 names `hooks/task complete` as the archive transaction, with the manual sequence described as what it performs.** `skills/taskflow/SKILL.md` previously stated the hand sequence — mark the documents `completed`, move the directory, close the Todo entry — as *the* procedure, and named `complete` only in the preferred-command list, which is exactly the path that bypassed the gates.
- **`task state in_progress` and `task progress` keep their mid-task behaviour through `--approval-only`.** They must not require a finished Plan — that is what they are working towards — so the shared file answers the narrower question for them rather than gaining a second copy.

### Compatibility

- **One deliberate break, and it is cheap to satisfy.** `task approve` now refuses a Plan whose `## Skills / Tools Used` has no `[Test]` line. A task that is mid-flight when this lands is unblocked by one command, `bash hooks/task unaided Test --considered 'testing strategy'`, which the refusal itself names. Nothing else about an in-flight task changes: the other three stages reconcile exactly as they did in 1.1.7, and `achieved/` is never re-validated because `approve` does not run there.
- **One rename with no alias, on purpose.** `hooks/install-merge-driver` is now `hooks/install-git-hygiene`. A script, local note, or global settings file that names the old file must be updated; the old name no longer exists, rather than shipping an alias that would keep two names alive. `hooks/session-start` calls the new name itself, so an install that relies on the hooks needs nothing.
- **No install command changes, and no hook gains an interpreter dependency.** The four manifests keep their shape, every `hooks-*.json` wiring file is untouched, and the new code is `git`, `awk`, `sed`, `grep`, `tr` and POSIX shell builtins. The suite still installs no language runtime on any of the three hosts.
- **`sessions.md` and `personal.md` stop appearing in `git status`, but only where they are untracked.** The exclude rules live in each clone's own `.git/info/exclude`, written by `hooks/install-git-hygiene` at SessionStart. Git applies no ignore rule to a tracked path, so the eight `sessions.md` copies already committed stay visible and are tracked until `TF-20261025-24d06c` clears them; a clone that deliberately commits one keeps seeing it change.
- **A desynced capability store is now reported as desynced, and nothing about it is repaired.** The gate's release condition, the shape of `evidence` and `released`, and every write are exactly as they were in 1.1.7. What changed is the message: it names the two numbers and both recoveries instead of calling the store a spent invocation. A store that is already desynced behaves as it did — every stage denies — and the message now says why.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `bash hooks/repository-check .` — `STATUS: pass`, `Orphan task directories: none`, `Stale task worktrees: none`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally, and recorded as skipped**, per the CI-first policy in `CONTRIBUTING.md` and `RELEASE.md`. The release commit's difference from `b2974de` — the last commit on `main` before this release began, CI run [`40198118903`](https://github.com/hkwuks/TaskFlow/actions/runs/40198118903), `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads: no `$repo/README`, `$repo/CHANGELOG`, `$repo/package.json` or `$repo/.*-plugin` path appears anywhere in `hooks/smoke-test`, and its release-surface coverage builds its own manifests and catalogs in a fixture rather than reading the shipped ones. The commit after it moves only the two marketplace catalogs, which `tools/workflow-affected` also does not put in the `smoke` set.
- The suite ran on all three hosts for every change this release ships: PR #92 run [`39805663545`](https://github.com/hkwuks/TaskFlow/actions/runs/39805663545) at `c8d8b51`, PR #93 run [`40060164765`](https://github.com/hkwuks/TaskFlow/actions/runs/40060164765) at `2167b52`, PR #94 run [`40095975655`](https://github.com/hkwuks/TaskFlow/actions/runs/40095975655) at `0e0dd01`, PR #95 run [`40104992240`](https://github.com/hkwuks/TaskFlow/actions/runs/40104992240) at `1f0ad3e`, PR #96 run [`40160703003`](https://github.com/hkwuks/TaskFlow/actions/runs/40160703003) at `f95e4d0`, PR #97 run [`40165030663`](https://github.com/hkwuks/TaskFlow/actions/runs/40165030663) at `f75d529`, PR #98 run [`40197462748`](https://github.com/hkwuks/TaskFlow/actions/runs/40197462748) at `6e247cd` — all `success`, seven jobs each. The suite grew from 82 sections at `v1.1.7` to 95 here.
- Each change carries its own local evidence in the Task Plan that landed with it. The gate's desync diagnosis has two: eight mutations on the bash suite — each reddening a named assertion, plus a byte-for-byte comparison of the two unchanged denial branches and the allow path against `main` (519, 510 and 0 bytes) — and five on the Windows suite, run through `run-hook.cmd` on a path with a space and Chinese characters. The TaskFlow Plan also records what those mutations did **not** prove, which is the reason they are worth reading: removing the store path's separator normalization leaves both suites green, because Git Bash never emits backslashes from `--absolute-git-dir`. The exclude rules carry a four-repository contract table, and the pre-write gate's three-way split carries its own (`achieved/2026-10-25-git-hygiene/plan.md`, `achieved/2026-10-25-gate-desync-diagnosis/plan.md`).

### Known limitations

- **The gate reports a desynced store; it does not recover one.** Catching up spends real invocations and starting over discards the release records, and the message states both costs without choosing. `hooks/task unaided` still names only the destructive path when it refuses the same store, because changing both writers' advice in one change would move two contracts at once — `TF-20261025-ef6c18` is where they reconcile.
- **A desynced store only arises when something outside the hooks damages it.** All three writers maintain the invariant, so the assertions cover a constructed state rather than one reachable in normal use.
- **A throw in `hooks/smoke-test-windows.ps1` past its launcher section hangs the suite instead of failing it** — measured at 100–500 seconds of silence locally, on `main` as well, so this release neither caused nor fixed it. A red Windows assertion therefore reaches CI as a `smoke (windows-latest)` timeout with no message. Recorded as `TF-20261025-645ef4`.
- **The pre-write gate's concept-class table is a hand-copied subset of the phase table**, and no assertion compares the two: the gate's PRD class omits `divergent exploration`, which the phase table names and `hooks/task unaided` accepts. `TF-20261009-8abbd6` owns that half.

## [1.1.7] — 2026-10-21

### Added

- **A task name is validated before it becomes a path (PR #89).** `hooks/task promote` joined whatever string it was given into `TaskFlowDocs/<name>/` and ran `mkdir -p` on it, so a name that was not an `YYYY-MM-DD-short-slug` — a mistyped `--size`, a stray `-rf`, an empty argument — became a directory rather than an error. Measured before the rule existed: `../evil` created a fully usable task directory *above* `TaskFlowDocs`, and `../../escaped` created one **outside the repository**. Neither was recoverable from the CLI. The rule now lives in one executable, `hooks/task-id`, and is checked by every entry point that turns a name into a path or reads one out of one — `promote`, `state`, `progress`, `approve`, `complete`, `archive`, `reopen`, and `unpromote` — before the join, not after. Nine bad shapes are refused by all seven entry points, and three of them carry a legal date with an illegal slug so the character-class half of the rule is exercised rather than the date half alone.
- **`hooks/task unpromote <todo-id> <reason>` undoes a promotion (PR #89).** A promotion made under a name you meant to change had no inverse: the directory was on disk, the Todo entry said `promoted`, and the only way back was to delete files by hand. `unpromote` removes the scaffold and returns the entry to `inbox`. It refuses in the four states where the directory has stopped being an empty scaffold — the entry is no longer `promoted`, the directory holds Git-tracked files, the Plan's `## Approval` has left `requested`, or a core document has left `> Status: planning` — because at that point undoing a promotion is a Git decision rather than a TaskFlow one.
- **`hooks/archive` compacts the entry it closes, and moves its prose first (PR #88).** A done entry kept every field it ever had plus the free-form Notes accumulated while it was worked. Measured at `01a067a`: eighty-five `done` entries held **89,554 of `todo.md`'s 114,226 bytes — 78%** — and the file had gone from 55 KB at `v1.1.1` to 114 KB at `v1.1.6`, about 12 KB per release. `archive` already owned the one moment an entry is known to be finished, and it was already editing that entry in place; it now reduces it to its heading plus `ID`, `Status`, `Goal`, `Task` and `Next action`. The prose is **moved, not dropped**: every non-blank line that is not a field line is appended to the achieved `plan.md` under `## Todo Record`, verbatim, because measured over 195 sentences just 2 appear in the archived documents — the Notes hold the reasoning, and the Plan records the decision. An entry with no achieved `plan.md` to link is left exactly as it is, since a `## Todo Record` heading at column 0 inside an entry would be a new section to every hook that splits on `## `. After the one-time migration of the existing entries: `todo.md` is **65,329 bytes**, down from 114,226.
- **`hooks/archive` backfills `- ID:` from an entry's heading (PR #88).** Entries written before the `- ID:` field existed carried their ID in the heading only, where `task get` could not reach them: nineteen of them, of which ten had no collision and are now reachable. The other nine keep no ID line, because the old numbering restarted per day of work and their ID already names a different entry. The backfill and the compaction land in **one commit** on purpose — `merge-todo` keys an ID-less entry by heading, so split across commits a merge spanning the boundary would conflict on all nineteen.
- **`bash hooks/repository-check .` names stale task worktrees (PR #87).** Removing a task's working tree was nobody's job: `.worktrees/` is ignored, so a leftover one costs nothing visible until the directory listing gets long — nine had accumulated on one machine before it was noticed. The check now lists every linked worktree whose branch is already in the base and whose tree is clean, and `hooks/archive` states the teardown together with its condition. The list never sets `needs`, because the check's exit code is a workflow verdict and folding housekeeping into it would make `needs-user-input` mean two things at once.
- **The `Hooks` workflow runs only the jobs a change can affect (PR #91).** Every pull request ran all six jobs, so a task archive paid for a three-OS smoke matrix it could not have changed. A `changes` job now classifies the changed paths through `tools/workflow-affected` and `smoke`, `release` and `evals` read its answer through `needs`; `todo-merge-audit` stays unconditional. On the archive pull request that carries this release's own task, `release` and `evals` were `skipped` and nothing else was. `concurrency` also cancels a pull-request run that a newer push has superseded — three pushes to one pull request used to queue three macOS jobs, the first two of which could not have told anyone anything the third would not.

### Changed

- **Task-name samples in `hooks/smoke-test` are literal rather than this repository's own directories (PR #91).** The tolerance half of the name rule used the live `TaskFlowDocs/*/` names as its samples, which is circular — a directory is there only because this same rule accepted it — and it made the suite's input depend on which branch was checked out. It also made the claim "no job reads a task directory" false while the classifier was asserting it: the loop read them through a relative glob, so a new or removed task directory *was* a smoke input. Five literal names replace it.
- **`hooks/reopen` writes `- Updated:` when the entry has none (PR #88).** A compacted entry carries five fields and `Updated` is not one of them, so the entry a reopen targets is exactly the case that has none. Leaving it out was not a stale value but a hard break: `hooks/task`'s `loadpairs` dies on an absent field, so the documented next step `task state <task> planning` failed right after `reopen` reported success. Reproduced on a five-field fixture: `reopen OK`, then exit 1.
- **`CONTRIBUTING.md` and `skills/taskflow/SKILL.md` state the teardown and the name rule where the phases are defined**, rather than leaving both to be inferred from a command's output.

### Compatibility

- **No install needs to change, and no hook gains an interpreter dependency.** The four host manifests keep their shape, every `hooks-*.json` wiring file is untouched, and the new code uses `git`, `case`, and POSIX shell builtins only. The smoke job still installs no language runtime — and the one place this release had to be corrected was exactly there: a new workflow assertion used PyYAML, which ubuntu's runner image ships and macOS's does not, so it passed on two hosts and never executed on the third.
- **A promotion made under a bad name is now refused rather than created.** Nothing that worked before stops working: every legal `YYYY-MM-DD-short-slug` is accepted, and the rule is the shape every task in this repository already has.
- **Existing Todo entries are compacted one time, in a reviewed migration, not by a hook on read.** A live entry keeps every field; only a closed one is reduced, and only `hooks/archive` does it, so `task next`, `task state` and `reopen` never see a shortened entry they write to.
- **`hooks/archive`'s output is byte-identical in a repository that never made a worktree.** The teardown instruction is printed only from a linked worktree, tested through Git's own `commondir` the same way `hooks/task`'s `worktree_kind` tests it.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `bash hooks/repository-check .` — `STATUS: pass`, `Orphan task directories: none`, `Stale task worktrees: none`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally, and recorded as skipped**, per the CI-first policy in `CONTRIBUTING.md` and `RELEASE.md`. The tagged commit's difference from `315472e` — the last commit on `main` before this release began, CI run [`39618744277`](https://github.com/hkwuks/TaskFlow/actions/runs/39618744277), `success` with all seven jobs green — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads: `grep -nE '\$repo/(README|CHANGELOG|package\.json|\.claude-plugin|\.codex-plugin|\.codebuddy-plugin)' hooks/smoke-test` returns nothing, so neither README nor any manifest reaches it, and its release-surface coverage builds its own manifests and catalogs in a fixture (`smoke-test:3646-3854`) rather than reading the shipped ones. The commit after it moves only the two marketplace catalogs.
- The suite ran on all three hosts for every change this release ships: PR #87 run [`39260513659`](https://github.com/hkwuks/TaskFlow/actions/runs/39260513659) at `3ac9dab`, PR #88 run [`39423844137`](https://github.com/hkwuks/TaskFlow/actions/runs/39423844137) at `931fe87`, PR #89 run [`39440741438`](https://github.com/hkwuks/TaskFlow/actions/runs/39440741438) at `68dbc5c`, PR #91 run [`39618244116`](https://github.com/hkwuks/TaskFlow/actions/runs/39618244116) at `9e1283d` — all `success`. The suite grew from 73 sections at `v1.1.6` to 82 here.
- Each change carries its own local evidence in the task Plan that landed with it: nine refused name shapes across seven entry points — three of which carry a legal date with an illegal slug, so both halves of the rule are exercised — and four refusal states for `unpromote` (PR #89); the compaction, the Notes destination, the ID backfill and the reopen round trip (PR #88); and six mutations for the CI classifier, each reddening its own assertion (PR #91).

### Known limitations

- **`hooks/repository-check`'s stale-worktree list under-reports on purpose.** Only ancestry is tested, so a squash- or rebase-merged branch reads as unmerged — a false negative, which is the safe direction when the alternative is inviting removal of a tree that still holds the only copy of a commit. A repository with no upstream has no base to compare against and says so.
- **`hooks/task`'s `findsec` still matches an entry by substring** where an exact ID would be the right comparison. Recorded as a follow-up in the task that found it rather than fixed there.
- **Skipped CI jobs render `skipped`, not green.** This repository has neither branch protection nor a ruleset, so nothing reads the checks; enabling one later would need `skipped` treated as passing, or every task-archive pull request would look stuck.
- **`tools/fixture-compare` and the new `tools/workflow-affected` are repository tooling, not shipped plugin runtime.** They live outside `hooks/` and are not covered by the every-hook-parses loop in the smoke suite; `workflow-affected` carries its own `bash -n` assertion inside that suite in place of it.

## [1.1.6] — 2026-10-18

### Fixed

- **A session in the base checkout now states the TaskFlow obligation (PR #82).** The entry-point line was gated on `TaskFlowDocs/` being absent, a condition no repository that has ever used TaskFlow can satisfy: the SessionStart routing hook creates `TaskFlowDocs/repository-docs/` itself, and `todo.md` is a tracked file, so both are present from the repository's first recorded request onward. The line was therefore dead code exactly where it was needed, and the state it went missing in is the one a session most often opens in — the base checkout. Its condition and its own applicability were exactly inverted: the harder a repository had used TaskFlow, the less it could ever be told how. The line is now keyed on there being no active task, and it distinguishes a repository with no active task from one that has not started TaskFlow at all. The branch report stays independent of it: the two answer different questions — "should this work have been recorded?" applies on every branch including the base one, while "is this branch's work unregistered?" has no meaning on a base branch — so a base checkout says the first and never the second.
- **`task approve` reconciles an invocation line against the Task version, not against the one record the gate attached to that stage (PR #84).** `hooks/capability-evidence` records a tool call without knowing which phase is running — the event does not say — and the gate attaches a stage by consuming the oldest unreleased line, so which capability a phase is *credited* with follows the order its document happened to be written. `approve` then required the `## Skills / Tools Used` bullet to name that exact one. Measured 2026-10-17 on 1.1.5: with `plan.md` written before `prd.md` — the common order, since the Plan is the phase in flight — an honest section was refused with `does not name the recorded capability`, while the same two names swapped passed. The section is specified as a *report* of what happened, so a required section could only pass by misreporting. An invocation line now reconciles against the version's invoke pool: every capability released as an invocation under this Task version. A name no invocation produced is still refused, the whole `Unaided` branch is unchanged, and — because the pool is read from `released`, not from `evidence` — a call still unconsumed in the queue backs nothing. The `Unaided` side keeps its exact per-stage match on purpose: that class was typed into `hooks/task unaided` and written back by that same command, so the recorded class and the declared class are one fact.
- **The Todo template is repaired, and the placeholder it carried is out of every hook's view (PR #86).** Four defects, all in `TaskFlowDocs/todo.md`'s own documentation rather than in any entry. The `## Item template` block sat **between live entries** instead of in the preamble. Its field list had drifted from what `hooks/task intake` writes — `- Next:` where the writer emits `- Next action:`, an `- External:` that no hook reads and `intake` never writes, and no `- ID:` or `- Added:` at all — so copying the template produced an entry the hooks could not read. The sentence after its sample was truncated mid-word (its bytes are unrecoverable — present in the file's first commit and untouched since — but its meaning is on record in the PRD of the task that created the template, so the replacement is not an invention). And an empty heading left behind by the buggy `intake` recorded in `TF-20260921-337ab8` sat between two real entries, duplicating a real entry's title. **Nothing parses markdown fences**, so the fenced `## T-YYYYMMDD-001 — Short title` inside the sample was a real section boundary to every hook: `task remove` would have written its tombstone block *inside the fence*, `summarize-state` would have printed the placeholder into every session's inbox, and `merge-todo` would have merged the sample's inner heading as an entry title. Two of those three were safe only by accident, because the skeleton happened to carry no `- ID:` line. The sample is now **indented four spaces**, which takes it out of every hook's view entirely, and the section sits in the preamble above `## Items` where it belongs.

### Changed

- **`plan.md` is the single owner of the Task version history (PR #85).** `prd.md` and `plan.md` each carried a `## Version History` section, hand-maintained in both, so the two drifted. The version itself was already the Plan's: `hooks/version` reads `> Task version:` from `plan.md`, and so does every other reader — `require_approval`, `capability-gate`, `session-record`, `summarize-state`. Nothing read the section at all (the four references in the repository were all writers) and nothing appended to it on a bump, so a kept copy was **stale by construction**: a v2 PRD still read `- v1 — planning.`. The PRD skeleton, the PRD outline in `references/artifacts.md`, and the Phase 1 "must state" list in `SKILL.md` drop it; the Plan skeleton and outline are untouched. Measured across the 75 archived tasks (excluding `old/`): `prd.md` carried the section in 70, `plan.md` in 73, both in 70.
- **The evidence ledger's attribution rule is stated where it is relied on (PR #84).** The queue is consumed oldest first and the stage is attached by the gate at the moment of release, so which record a stage spends follows the order the documents are written, not the order the calls were made; a stage that invokes twice leaves its extra record to the next stage. That was true in 1.1.5 and undocumented. It is now written into `hooks/capability-gate` at the line that does it, `hooks/README.md`, both READMEs, `skills/taskflow/SKILL.md`, and `references/artifacts.md`.
- **The orphan the readiness check had reported since 1.1.3 is gone.** `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/` entered the repository inside a release commit rather than through a task branch, so no Todo `- Task:` line ever named it and `hooks/repository-check` had been pinned at `needs-user-input` ever since — a light that is always on says nothing about whether a *new* orphan appeared. `da2afa1` restores the missing Todo record; the documents are untouched. `bash hooks/repository-check .` now reports `STATUS: pass`.

### Compatibility

- **No install needs to change, and no hook gains an interpreter dependency.** The four host manifests keep their shape, every `hooks-*.json` wiring file is untouched, and the new code uses `git`, `case`, and POSIX shell builtins only. The smoke job still installs no language runtime.
- **`task approve` accepts more than it did, and refuses nothing it accepted before.** The new rule is a widening on the invocation side — a stage line naming any capability the version released as an invocation now passes, where before it had to name that stage's own record. It is still a closed set: a name that appears in no released record of the version is refused, and a capability declared only as `Unaided` cannot be claimed as an invocation.
- **Existing `prd.md` files keep their `## Version History` section.** Nothing removes it, and nothing that read it exists. Only tasks promoted from 1.1.6 onward get the Plan-only shape, and the PRD keeps its `> Task version:` line, which `hooks/version:31-35` requires of every existing core document.
- **Existing Todo entries are unaffected by the template repair.** The repair is confined to the sample's own documentation and to one orphan heading; no entry's fields, status, or ID moved.
- **The entry-point line is now printed in more states than before, which is the point.** A base checkout of a used repository prints a short block it did not print in 1.1.5, whose heading distinguishes a repository with no active task from one that has not started TaskFlow at all. It is still suppressed where the question is not meaningful — inside an active task, and where the branch report would be noise.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `bash hooks/repository-check .` — `STATUS: pass`, `Orphan task directories: none` (exit `0`; it had been `needs-user-input` since 1.1.3).
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/smoke-test` — **not run locally, and recorded as skipped**, per the CI-first policy in `CONTRIBUTING.md` and `RELEASE.md`. The tagged commit's difference from `a4f4851` — the last commit on `main` before this release began, CI run [`39140167985`](https://github.com/hkwuks/TaskFlow/actions/runs/39140167985), `success` — is the four manifests, the two README version samples, and this section. None of those is a surface the suite reads: its only reads of the working tree are `TaskFlowDocs/todo.md`, `skills/taskflow/`, `hooks/capability-gate`, `CONTRIBUTING.md`, `CODE_STYLE.md`, and `RELEASE.md`, and its release-surface coverage builds its own fixtures rather than reading the shipped manifests or catalogs. The commit after it moves only the two marketplace catalogs.
- The suite ran on all three hosts for every change this release ships, while each was a pull request: PR #82 run [`39039683362`](https://github.com/hkwuks/TaskFlow/actions/runs/39039683362) at `c598187`, PR #84 run [`39122635240`](https://github.com/hkwuks/TaskFlow/actions/runs/39122635240) at `3b28bb0`, PR #85 run [`39140042824`](https://github.com/hkwuks/TaskFlow/actions/runs/39140042824) at `5bb1e60`, PR #86 run [`39137413782`](https://github.com/hkwuks/TaskFlow/actions/runs/39137413782) at `ece1b83` — six jobs each (`evals`, `release`, `smoke` on ubuntu/macos/windows, `todo-merge-audit`), 73 `ok` sections on the smoke job. PR #83 carries the archive of PR #82's task and changes no distributed file.
- Each change carries its own local evidence in the task Plan that landed with it: mutation directions for the four obligation states and for the version-wide capability pool (three mutations, each reddening a different assertion), the three Todo-template mutations, and the promoted-document assertions for the version history.

### Known limitations

- **The evidence ledger still cannot say which phase made a call, and 1.1.6 states that rather than fixing it.** `capability-evidence` sees the tool call, not the phase; the gate attaches the stage when it releases a document. `approve` no longer *depends* on the attribution being right — it checks a name against the version's released invocations — but which stage a record is credited to in the release record is still decided by write order. Closing that needs the host to say which phase is running, which no wired event carries.
- **`hooks/merge-todo`'s preamble ownership is unchanged, and moving the template into the preamble enlarges the surface it covers.** The driver takes the preamble from *ours* and silently discards the other side's preamble edits. That is pre-existing behaviour, recorded as a follow-up rather than fixed here.
- **`skills/taskflow/SKILL.md:58` and `:148` still name `external identifier/link` as a Todo field.** No hook reads it and `hooks/task intake` never writes it. Aligning the template with the writer was this release's scope; rewriting that rule was not.
- **The version-history rule is not enforced for existing documents.** No hook refuses a `prd.md` that carries the section, and none was added, because the section is inert — nothing reads it.
- Carried forward from 1.1.5, unchanged and still unmeasured: the CodeBuddy wiring has never run on a live CodeBuddy host (its contract is read out of the packaged CLI's shipped bundle, so a silent no-op on a real install would look exactly like a phase where nothing happened); Codex and dsh are deliberately left ungated, because wiring either would produce a gate that silently allows every write; the Trae wiring has never run on a live Trae host; `Agent` and `mcp__.*` reaching `PostToolUse` is inferred from the tool-call lifecycle rather than measured; a leading UTF-8 BOM makes both gate hooks no-op; and `Bash` can still write the evidence store directly.

## [1.1.5] — 2026-10-11

### Fixed

- **A stage can now be released on a host that has no pre-write gate (PR #80).** `hooks/task approve` reconciles every required stage against `<absolute-git-dir>/taskflow/released`, and the pre-write gate was the only writer of that file. Three of the five supported hosts wired no tool-call event at all, so on those the gate never ran, `released` was never created, and `approve` refused forever — printing, as its remedy, the very `hooks/task unaided` command that could not work. Since `approve` is the only sanctioned writer of the Approval block, `in_progress`, `complete`, and the archive were all unreachable there, and the only way forward was to hand-write an approval the gate would then accept. `hooks/task unaided` now writes the release record itself, so a declaration releases its stage on any host, with or without a gate. Both lines are always written together and in that order — the gate releases a stage when the evidence holds more lines than the highest sequence already released, so a release without its matching `evidence` line would put `consumed` above the evidence and deny every stage from then on. The write is idempotent per version and stage, it never overwrites a line the gate wrote, and `approve` is unchanged.

### Added

- **CodeBuddy is a gated host (PR #80).** `hooks/hooks-codebuddy.json` gains `PreToolUse` (`Write|Edit`) and `PostToolUse` (`Skill|Agent|Task`, `mcp__.*`), running `capability-gate` and `capability-evidence` unchanged — no hook script gains a host branch, the same contract-match discipline Trae was wired under. The contract was read out of the packaged CLI (`@tencent-ai/codebuddy-code@2.137.0`) because CodeBuddy's own two documentation surfaces disagree: its CLI hooks reference names the write tools `Write`/`Edit` and reads `tool_input.file_path`, while a second, older surface names them `write_to_file`/`replace_in_file` with a camelCase `filePath`. The shipped bundle settles it — the tool-name enum carries `WRITE="Write"` and `EDIT="Edit"`, `PermissionUtils` reads `file_path` for both, and MCP tools are built as `mcp__<server>__<tool>`; the lowercase spellings reach the bundle only as telemetry aliases that collapse to the same metric key, never as an event's `tool_name`.

### Changed

- **`hooks/task unaided` changes meaning on every host, not only on gate-less ones.** Previously a declaration registered the phase but the gate released it, at document-write time; now the declaration releases it immediately. The user-visible result is the same — the stage is released and the document is writable — but a declaration now leaves a release record even when no document follows, which is exactly the record `approve` reconciles against. `hooks/task unaided` still records an explicit declaration, never a disguised invocation, so the gate's boundary is unchanged: it still refuses every write with no record behind it.
- **The gate's host set is stated from the wiring rather than from prose.** `skills/taskflow/references/runtime.md`, `hooks/README.md`, and both READMEs now say the gate is wired on Claude Code, CodeBuddy, and Trae, and each project states **two** conditions for wiring a new host rather than one: a tool-call event, and a tool name the scripts already match carrying the written file's path. The sentence that previously claimed nothing else in TaskFlow depended on a gate — the claim the deadlock rested on — is gone, replaced by what `approve` actually requires.

### Compatibility

- **Two hosts are deliberately left ungated, and both are now pinned as such.** Codex emits `PreToolUse` and can deny, but its `apply_patch` tool carries the patch text under `tool_input.command` and no file path, so the gate would read nothing and allow every write. dsh delivers `tool_input.file_path` correctly, but its Claude Code bridge forwards `tool_name: exec.name` with no translation table and its file tools register as `write`/`edit`, while both the matchers and the hooks' own `case` arms are case-sensitive — so a `Write|Edit` matcher fires on nothing and the script is never even reached. Wiring either would produce a gate that silently allows every write while the repository and the docs both claimed one was present. The smoke suite now fails if `PreToolUse` reappears in `hooks-dsh.json` or `apply_patch` in `hooks-codex.json`.
- **No install needs to change, but CodeBuddy installs need one confirmation step.** `hooks-dsh.json` and `hooks-codex.json` are untouched, and no hook gains an interpreter dependency. On CodeBuddy, hooks the user has not confirmed in the `/hooks` panel do not take effect — the panel is the host's authoritative entry point — so a CodeBuddy install that has not confirmed the new gate and recorder hooks will run the same flow it ran before, with stages released by `hooks/task unaided` instead of by a gate.
- **`hooks/task` gains no new failure mode.** Its refusals are unchanged: an invalid stage, a missing `--considered`, or a concept class outside the vocabulary still exits `2` and writes nothing; a Plan with no readable `> Task version` now fails before the first write rather than after it.

### Verification

- The `Hooks` workflow reports `success` for this branch — PR #80, run [`38149885979`](https://github.com/hkwuks/TaskFlow/actions/runs/38149885979): `smoke (ubuntu-latest)`, `smoke (macos-latest)`, `smoke (windows-latest)`, `release`, `evals`, and `todo-merge-audit`.
- `bash hooks/smoke-test` — exit `0`, `ALL SMOKE PASSED`, 72 `ok` sections (68 before).
- Two mutation directions, each red under its own assertion and each reverted afterwards with the files byte-identical to their pre-mutation state: removing the `released` write in `hooks/task` → `FAIL unaided did not write the release record`; removing `PreToolUse` from `hooks/hooks-codebuddy.json` → `FAIL hooks/hooks-codebuddy.json is missing "PreToolUse"`.
- New coverage: a fixture that runs **no hook at all** and declares both stages, then requires `approve` to reconcile and write the Approval block; a fixture proving a declaration never overwrites the gate's own release line; and a section pinning that the unwired hosts stay unwired.
- `bash hooks/release-check .`, `bash hooks/repository-check .`, `quick_validate.py skills/taskflow` (`Skill is valid!`), `git diff --check`, `bash -n` on every hook script, and `bash:3.2` parsing in Docker for the three scripts under the compatibility floor — all recorded in the task Plan, which landed with the change in PR #80.

### Known limitations

- **The CodeBuddy wiring has never run on a live CodeBuddy host.** Its contract is read out of the packaged CLI's shipped bundle, not observed in a session. The bundle is authoritative about its own tool names and payload fields, but it says nothing about the transport: if the event does not reach the script with these names on a real install, the gate would be a silent no-op. `runtime.md`, the smoke section, and the PR body all say *packaged CLI*, not *measured*, for that reason. A first run on CodeBuddy either confirms it or corrects it.
- **Codex would need the gate's path resolution changed, not just a wiring file.** Making it gated means parsing `apply_patch`'s patch text for the `*** Update File: ` / `*** Add File: ` / `*** Delete File: ` directives, looping because one call may touch several files, and resolving each relative path against `cwd` — Codex states that file references can only be relative. That is a new failure surface, so it is left to a separate task.
- **dsh would need lowercase arms inside both hooks.** The tool-name mismatch is not fixable from the wiring file, and adding the arms widens what `capability-gate` and `capability-evidence` accept, so it is also left to a separate task. On dsh (and on Codex) a stage is released with `hooks/task unaided`.
- Unchanged from 1.1.4, and still unmeasured: the Trae wiring has never run on a live Trae host; `Agent` and `mcp__.*` reaching `PostToolUse` is inferred from the tool-call lifecycle rather than measured on Claude Code; a leading UTF-8 BOM makes both gate hooks no-op; and `Bash` can still write the evidence store directly.
- Pre-existing: `bash hooks/repository-check .` still reports the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/`, as it did on 1.1.3 and 1.1.4.

## [1.1.4] — 2026-10-10

### Added

- **Trae IDE is a fifth host (PR #70).** Trae has no plugin marketplace a third-party repository can publish to, so its install is a documented copy rather than a plugin command: `hooks/hooks-trae.json` is written in Trae's own `hooks.json` format and copied to `<project>/.trae/hooks.json`, and `skills/taskflow` is copied to `.trae/skills/taskflow`. The wiring runs the same three events the Claude Code file runs — `SessionStart`, the pre-write gate on `Write|Edit`, and the capability recorder on `Skill` and `mcp__*` — reusing `session-start`, `capability-gate`, and `capability-evidence` unchanged; no hook script gains a host branch. One thing had to be discovered by running it: Trae injects `CLAUDE_PROJECT_DIR` and **no** plugin root, and `CLAUDE_PLUGIN_ROOT` alone decides `session-start`'s output shape, so unset it emits a top-level `additionalContext` that Trae discards silently. `hooks-trae.json` therefore sets it on the command line, exactly as `hooks-dsh.json` does.
- **Phase 1 gains `divergent exploration` as its own concept class (PR #69).** The class was `requirements elicitation and framing`, and its capability column read as *producing a document*, so an ideation capability had nothing in the phase table to match and the phase converged straight to `prd.md`. That failure was silent by construction: `unaided` writes an evidence record, and a record written for a stage that is already released still exits `0`, so a class the vocabulary rejects leaves no trace to notice. The class is now `requirements elicitation and framing; divergent exploration`, `hooks/task`'s `concept_class_re` is widened, and a smoke assertion compares the phase table's class column against the regex **in both directions** — a class added to either copy alone fails. `SKILL.md` states a decidable diverge-before-converge condition; it remains a naming of what to look for, not a mandate.
- **The session entry point states the TaskFlow obligation instead of going silent (PR #73).** `hooks/summarize-state` already worked out whether the repository has a task and a Todo, and when the answer was no it said nothing at all. A repository that had never used TaskFlow got no SessionStart output — the hook exited on the first missing directory, so the session began with no sign that an entry path exists. It now states the boundary there (applicable work is recorded first in `TaskFlowDocs/todo.md`; read-only work is not; an explicit `$taskflow` request opts research in) using the wording `SKILL.md` already carries, and creates nothing: no directory, no Todo, no intake. Separately, taking over a workstream that was never registered triggered nothing — a continuation reads as a continuation, and a new session or a changed implementation detail is never by itself a new-task trigger, so unregistered work could be carried a long way with nothing ever asking whether it should have been recorded. A branch no task directory matches is now reported, `achieved/` included, because work that was registered and then archived is registered work.

### Changed

- **A resume entry is a condition, not a judgement (PR #68).** `sessions.md` was optional and its trigger was "when cross-session or cross-agent continuation is useful" — undecidable from the state at hand, so nothing ever required an entry. Two of 88 task directories had the file, both written by the SessionStart hook, and neither carried the Agent-owned `Last completed` or `Next step` the handoff depends on. The trigger is now the task's own phase: a session that ends while its task is not `completed` writes the entry.
- **Parent and child tasks have a coordination rule (PR #68).** `## Related Tasks` gains direction (`Parent`/`Children`, with `Related` kept as the symmetric link) and a child records the parent Task version it planned against. A child that finds a parent requirement wrong reports it in its own `plan.md` and never edits the parent's documents; the parent's requirements change only through its own User-change trigger, in its own working tree, by whoever owns that task.
- **A re-worded Todo no longer lands silently beside the item it duplicates (PR #68).** `hooks/task intake` refused only byte-identical goals. It now reports word-overlap candidates for live entries on **standard error** — never stdout, whose contract is the single `intake OK: <id>` line whose last field callers read the ID out of — capped at three and carrying no verdict. The judgement stays with the Agent, and `SKILL.md` now requires it: compare item against item and request against task before planning, tell the user, and never merge, close, or re-scope another entry alone.

### Fixed

- **`hooks/task intake` no longer writes a trailing space into the Todo heading it creates (PR #68).** When the 80-byte cut landed inside a run of spaces, the `## ` heading kept one — the one line in `todo.md` reviewers diff, where `git diff --check` reported it on every review.

### Compatibility

- **Trae carries no version literal, no manifest, and no catalog pin.** It copies `hooks/hooks-trae.json` and the skill directory, so there is nothing to bump and nothing to pin; the six files that carry a version literal and the two marketplace catalogs are unchanged in shape.
- **Existing installs need no action.** The four manifests that already existed keep their shape, `hooks.json` and the Codex, CodeBuddy, and dsh wiring files are untouched, and the new file is additive. Trae's install is opt-in and is a copy, not an upgrade path — re-copy `skills/taskflow` after a TaskFlow update.
- **The entry-point change is user-visible and is the one to expect noise from.** A repository with no `TaskFlowDocs/` now prints a three-line block every session, and a branch matching no task directory prints a two-line report. Both are suppressed where the question is not meaningful — a base branch, a detached HEAD, a non-repository directory, a task worktree — and the slug match is a suffix heuristic that prefers under-reporting, because over-reporting would put a line in every session.
- **`sessions.md` and the related-task direction are discipline, not mechanism.** No hook refuses a Plan that skips the entry or omits `Parent`/`Children`; the conditions are read, not enforced.
- **The concept-class vocabulary is wider, not narrower.** Every class accepted before is still accepted; `divergent exploration` is added. `hooks/capability-gate` is byte-identical — per-stage display classes do not change.
- **No hook gains an interpreter dependency.** The smoke job still installs no language runtime, and the new code uses `git`, `case`, and POSIX shell builtins only.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/repository-check .` — exits `2` (`needs-user-input`) on the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement`, which no Todo `- Task:` line names. Recorded rather than repaired here: it is pre-existing, it was recorded the same way in 1.1.3, and repairing it is a bookkeeping change a release does not carry.
- `bash hooks/smoke-test` — **not run locally, and recorded as skipped**, per the CI-first policy. The release commit's difference from `95d3552` — the last commit on `main` before this release began, CI run `38061030542` on `main`, `success` — is the four manifests, the two README version samples, and this section, which the suite does not exercise; the commit after it moves only the two marketplace catalogs. The suite ran on all three hosts for each change this release ships, while each was a pull request: PR #68 run `37804479152`, PR #69 run `37955222114`, PR #70 run `37955445883`, PR #73 runs `38058859275` and `38058995475`.
- Each change carries its own local evidence in the task Plan that landed with it: mutation directions for the concept-class reconciler and the entry-point assertions, byte-for-byte `intake` stdout comparison against the unmodified hook, and the Trae install exercised in a scratch project.

### Known limitations

- **The Trae wiring has never run on a live Trae host.** Every Trae statement is from `docs.trae.cn` as read on 2026-10-09 — a different standing from the CodeBuddy and dsh notes, and from the Claude Code 2.1.282 measurement. `tool_input`'s field names are the weak point: both hooks fail open, so a denial that never fires and an evidence line that never records look exactly like a phase where nothing happened. It is labelled read-not-measured at the wiring site in `runtime.md`, in `hooks/README.md`, in both READMEs, and in the Plan.
- **The entry-point branch test is a suffix heuristic.** The base-branch check is by literal `main`/`master` name and does not resolve the remote default branch, so a repository whose default branch is named otherwise gets one extra line; and a branch `fix/foo` matches a task `2026-01-01-foo-extra`. Under-reporting is the deliberate side.
- **The wider "registered work that has no Todo" case still has no signal.** The obligation is stated only where `TaskFlowDocs/` is absent; a repository that created the directory and never recorded anything is unchanged. Tracked as `TF-20261009-cc463b`.
- **The overlap report is a wording heuristic.** Its threshold was tuned against this repository's own `todo.md`, with a containment term deliberately dropped because it made every entry naming a common file look related.
- **The child's "parent moved to a new version" rule has no executable check** — it needs to read two task directories, and one task's directory is not visible from another task's worktree — so it is stated and pinned but not enforced.
- **The landing rule's draft boundary remains a convention**, not a mechanism: no CI job fails if a pull request is merged before its documents are in it.
- Unchanged from 1.1.3: `Agent` and `mcp__.*` matching is inferred from the tool-call lifecycle rather than measured; a leading UTF-8 BOM makes both gate hooks no-op; `Bash` can still write the evidence store and `reference/index.md` is not gated; the newer hooks are recorded `100644`.
- Pre-existing: `bash hooks/repository-check .` still reports the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/`; it does so on 1.1.3 as well.

## [1.1.3] — 2026-10-01

### Fixed

- **`hooks/reopen` undoes what `hooks/archive` wrote into the Todo.** Reopening an archived task moved the directory back to the active root and stopped there, leaving the entry's `Task:` line pointing at `TaskFlowDocs/achieved/<task>/`. `hooks/task` locates an entry by the literal substring `TaskFlowDocs/<task>/`, which that spelling does not contain, so the first `state`, `get`, `progress`, or `complete` after a reopen failed with `Todo entry not found` — and the only way to continue was to hand-edit `todo.md`. Measured in a live session on 2026-10-01 and recorded there as `TF-20261001-da6047`. `reopen` now writes `Task:` back to the active root, `Status: promoted`, a reopen-specific `Next action`, and `Updated:`, and it carries the three guarantees `archive` has: a fail-closed preflight, a rollback, and a post-write verification. The ordering is part of the fix rather than an accident of it — every file-content change is made while the tree is still in its original layout, so the single `mv` is the last mutation and the rollback never has to put a file back into a directory that has already moved out from under it.

### Changed

- **The task-document language rule binds the document, not whoever drafts it.** A capability invoked for a phase supplies a shape to fill, and prose folded in from it is written in the user's working language exactly as prose written directly is; the language of a template is not a policy adopted along with it. The scaffold exemption now covers any skeleton rather than `hooks/task promote`'s alone, and states where it ends: an unedited scaffold heading may stay in the language it arrived in, and it follows the rule once edited. The boundary the hooks read is unchanged.
- **The landing rule is two independent questions, not one.** A task's documents — its PRD, Spec, and Plan, the verification record written into the Plan, and the archive — land on the task's branch inside that task's own pull request, whatever the author's push permission. Push permission routes only the bookkeeping that belongs to no task: a Todo entry edited on its own, a `reopen`, release execution, and documentation maintenance with no task behind it. The section previously stated one permission criterion with a list of covered classes beneath it, which read as covering every change; a task's documents could then be pushed to the base outside its pull request, and on 2026-10-01 that happened twice in a row — one Plan record had to be cherry-picked onto `main`, and two archives were pushed after their merges.
- **A task's pull request is opened as a draft, and marked ready only once its documents are in it.** The Plan record and the archive can only be written after the branch is pushed and CI has run, so a merge otherwise arrives before the documents do. A draft is a state GitHub enforces and a reader sees; a sentence in the body is only a request.
- **A task's landing claim is recorded in that pull request, not written back afterwards.** Because the verification record itself now lands inside the pull request, a fact that exists only once the merge has happened has no place in the task's documents — writing it back would be a task document pushed to the base outside its own pull request. Such a criterion is stated as a check, and the merge topology is the evidence.
- **CI is named the test authority.** `CONTRIBUTING.md` and `RELEASE.md` now say that the smoke matrix runs on three hosts for every pull request and every push to `main`, so what stays local is what CI does not run — the Skill validator and `git diff --check`. Both READMEs' description of the check policy follows.

### Compatibility

- **No hook gains an interpreter dependency.** The smoke job still installs no language runtime, and the four host manifests and the `hooks.json` wiring are unchanged.
- **`reopen`'s Todo rewrite touches only the entry it retrieves.** Entries left broken by an older `reopen` are not repaired retroactively — `hooks/task` still cannot find them, and the remedy for those is to correct the `Task:` path by hand once, as it was before this release.
- **The rule changes are statements, not mechanics.** The landing rule, the landing-claim rule, and the artifact-language rule live in `CONTRIBUTING.md`, `RELEASE.md`, and the Skill. They change what is written and where it is recorded; the pre-write gate, the evidence store, the escape hatch, and every hook's behaviour are untouched apart from `reopen`.
- **All four hosts see the same rule text and the same `reopen` fix**; no host-specific path changed.

### Verification

- `bash hooks/release-check .` — `STATUS: pass`.
- `quick_validate.py skills/taskflow` — `Skill is valid!`
- `git diff --check` — clean.
- `bash hooks/repository-check .` — exits `2` (`needs-user-input`) on the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement`, which no Todo `- Task:` line names. Recorded rather than repaired here: it is pre-existing, it was recorded the same way in 1.1.2, and repairing it is a bookkeeping change a release does not carry.
- `bash hooks/smoke-test` — **not run locally, and recorded as skipped**, per the CI-first policy this release records. The release commit's difference from `fdc4139` — the last commit on `main` before this release began, CI run `36880093919` on `main`, `success` — is the version literals and this section, which the suite does not exercise; the commit after it moves only the two marketplace catalogs. The suite ran on all three hosts for each change this release ships, while each was a pull request.
- The `reopen` fix was verified locally by extracting the reopen section of `hooks/smoke-test` and running it against an equivalent fixture, because the full suite aborts in its no-interpreter section on the Windows/MSYS host this was developed on. Swapping the pre-change `hooks/reopen` back in fails the first new assertion, so the assertions are not vacuous. The same assertions ran in the three-host matrix on PR #65 (run `36820873430`).

### Known limitations

- **The landing rule's draft boundary is a convention, not a mechanism.** No CI job fails if a pull request is merged before its documents are in it; the draft state is what makes it visible.
- **The landing-claim rule is prose only.** No hook refuses a Plan that promises to write a result back after the merge; the rule is read, not enforced.
- **Entries broken by an older `reopen` are not repaired retroactively.** `hooks/task` still cannot find an entry whose `Task:` path points at `achieved/`.
- Unchanged from 1.1.2: `Agent` and `mcp__.*` matching is inferred from the tool-call lifecycle rather than measured; a leading UTF-8 BOM makes both gate hooks no-op; `Bash` can still write the evidence store and `reference/index.md` is not gated; the newer hooks are recorded `100644`.
- Pre-existing: `bash hooks/repository-check .` still reports the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/`; it does so on 1.1.2 as well.

## [1.1.2] — 2026-09-30

### Changed

- **The task-document language rule names its English lines instead of naming every section heading.** `skills/taskflow/references/artifacts.md` and `skills/taskflow/SKILL.md` no longer put all `## ` section headings on the machine side of the boundary. The English list is now the section headings and entry headings `hooks/` matches by exact text (`## Approval`, `## Skills / Tools Used`, `## Verification / Review`, `## Change Log`, `## Items`, `## Removed`, `## Active / Resumable`, `## Closed / Reference Only`, `### Step N`, `### SN`), the `## Approval` fields, Todo field names, and the `> Task version:` / `> Status:` / `> Current Task version:` / `- Status:` lines and `- [ ]` / `- [x]` markers. A section heading outside that list is prose and follows the user's working language; translating one is safe because the hooks read the `## ` prefix as the section boundary and never the words after it. `hooks/task promote` still writes its own English scaffold, so a newly created document's headings arrive in English regardless.

- **The repository-document index no longer records whether a personal rule exists.** `TaskFlowDocs/repository-docs/index.md` is committed while `TaskFlowDocs/repository-docs/personal.md` is not, so the `personal-rule` row and the `Status: present` / `Status: not present` line made the tracked index permanently modified on any clone that had a personal rule — the uncommitted-but-tracked state that makes the next checkout refuse to move, the same class `57d507a` fixed for the check date. The row is now unconditional and reads `Exists: local` instead of the filesystem, and presence is reported by the `- Local personal rules …` session route line, so the committed index is byte-identical with and without a personal rule. `SKILL.md` and `references/artifacts.md` describe the split.

### Fixed

- **The task-document language rule is now recorded in the changelog.** It shipped inside `fix: require an approval before progress and completion` with no changelog entry and no mention of language in that commit message, so neither `git log -S"working language"` nor this file could find it. Recorded here retroactively rather than rewriting that commit's history.
- **A Todo title is cut on a character boundary instead of mid-byte.** `hooks/task intake` derived the entry heading with `substr(goal, 1, 80)` while the same script sets `LC_ALL=C`, where awk counts bytes, so a goal whose 80th byte fell inside a UTF-8 sequence wrote an invalid byte into the tracked `TaskFlowDocs/todo.md`. The 80-byte cap stays — it is what keeps the ID digest and the index bytes host-independent — and the cut now backs off to the last whole character, leaving a pure-ASCII goal byte-for-byte unchanged.
- **`hooks/task intake` records the host that ran it as the Todo owner.** The entry template wrote `- Owner: Codex` as a literal, so an entry created on Claude Code, CodeBuddy, or dsh claimed Codex. It now applies the detection `hooks/session-record` already uses and writes `Claude`, `Codex`, or `Unknown`.
- **`hooks/task progress` fails instead of dropping a verification line.** When the Plan carried no `## Verification / Review` — a translated or mistyped heading — the line was written nowhere and the command still printed `progress OK` and exited 0, so the verification was silently gone. It now exits nonzero and, because the write path is a temp file that is discarded on failure, leaves the Plan byte-identical.
- **The pre-write gate no longer fails open on Windows paths.** Claude Code delivers `tool_input.file_path` with backslashes there (claude-code #83877, #64432), and the gate extracted the task directory with `${file_path%/*}` — which finds no separator in a backslash path. The task directory came out as the whole path, the not-a-task-document guard fired, and every stage write was allowed with no output at all. Measured on 1.1.1: one document denied with forward slashes and allowed with backslashes, in the same repository. Nothing reported that the gate had stopped, and because the gate is the only writer of `released`, that record was never created on Windows either — so `task approve` failed with "was never released by the pre-write gate" for every task there, while naming the one command that could not fix it. The path and the event `cwd` are now normalized at entry, before any path test, and the Windows suite feeds the backslash form the host actually sends; it fed forward slashes before, which is how this shipped behind a green job.
- **The gate's regression fixtures escape backslashes for JSON.** The first version of the new assertion fed a raw backslash into the hand-written event, putting `\c` and `\r` in it — not escapes JSON defines. The parser rejected the whole event, the hook exited 0, and the write was allowed: the fixture reproduced the defect instead of detecting it. Escaping now happens where the host does it, in the JSON layer.

### Compatibility

- **Nothing else about the gate moves.** The evidence store and its format, the escape hatch, the `hooks.json` wiring, and the manifest shape are unchanged; the fix is one normalization at the gate's entry and one more on the event `cwd` it joins a relative path onto. No host gains a runtime dependency.
- **A task blocked at `approve` on Windows needs no repair beyond installing this release.** With the gate actually running, the stage is released the next time the document is written, or declared with `hooks/task unaided <stage> --considered "<concept class>"`. Plans approved before this release are not re-validated.
- **Claude Code only, unchanged from 1.1.1.** Codex, CodeBuddy, and dsh carry no gate.

### Verification

- `bash hooks/smoke-test` — the gate section asserts that both spellings of one file get one verdict: unreleased denied twice, released allowed twice, and a non-task path and an `achieved/**` path still no-ops, each case fed once as written and once with every separator flipped. The backslash `cwd` plus relative-path form is driven separately, since `cwd` is joined and normalized with the path. The new assertions were run against the un-normalized gate first and are red there (the backslash case is allowed), then green against the fix.
- `bash hooks/release-check .` — `STATUS: pass`.
- `quick_validate.py skills/taskflow` — Skill is valid!
- `git diff --check` — clean.
- The Windows suite drives the gate and the escape hatch through `run-hook.cmd` on a repository path containing a space and Chinese characters, now feeding the native backslash `file_path` and a backslash `cwd`.
- **The full suite cannot run on the Windows/MSYS host this was developed on** — it aborts in the no-interpreter section, and the unmodified base fails in the same place. `smoke (macos-latest)` adjudicates the bash 3.2 + BSD userland floor and `smoke (windows-latest)` the Windows behaviour; both passed on PR #61 (run 36700345485).

### Known limitations

- **1.1.1 still fails open on Windows; this release is what fixes it.** The defect was found in a live session rather than by the suite, because a repository edit does not reach an installed plugin until a release and reinstall. Verifying the installed 1.1.2 in a real session — a `prd.md` written through the host's own backslash path must be denied — is the remaining step, tracked as `TF-20260929-3fc4b8`.
- Unchanged from 1.1.1: `Agent` and `mcp__.*` matching is inferred from the tool-call lifecycle rather than measured; a leading UTF-8 BOM makes both hooks no-op; `Bash` can still write the evidence store and `reference/index.md` is not gated; the newer hooks are recorded `100644`.
- Pre-existing: `bash hooks/repository-check .` still reports the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/`; it does so on the previous release too.

## [1.1.1] — 2026-09-28

### Added

- **A pre-write gate on `prd.md` / `spec.md` / `plan.md`.** The stage record added in 1.1.0 was shape-only: `Unaided — …` and a real invocation are the same text, so an overlooked phase could not be told from a compliant one, and the ordering it asked for — invoke before the first body write — was checked by nothing. On Claude Code a `PostToolUse` hook now appends one `kind|capability` line per real `Skill`, agent, or MCP call to `<absolute-git-dir>/taskflow/evidence`, and a `PreToolUse` hook refuses the first body write of a stage document in an active task directory until that stage can be released against one. Nothing is read out of the document, so no wording passes the gate. The store lives in the git directory: per worktree, invisible to `git status`, left alone by `version`, and unaffected by compaction or a changed session id. One invocation is spent by one stage, so writing `prd.md` and then `spec.md` needs two.
- `hooks/task unaided <PRD|Spec|Plan> --considered "<concept class>"` — declares a phase that ran without a capability and releases its stage. It is the single place a concept class is validated, and a class outside the phase vocabulary exits `2` with the vocabulary printed.

### Changed

- **`hooks/task approve` reconciles the stage record instead of pattern-matching it.** Each required stage line is checked against the release the gate wrote: an invoke line must name the capability that really was invoked, an `Unaided` line must carry the class that really was recorded, and a stage with no release fails closed before any Approval field is written. It prints how many stages were released by an invocation and how many unaided, so a task that declared every phase unaided is visible rather than silent. The large-task concept-class branch and the "invoke line is empty" branch are deleted — the store already guarantees both, and a concept class is validated only at the command that can write one.
- **The stage record moved out of `plan.md`.** `## Skills / Tools Used` is a report of what happened, reconciled at approve, rather than a declaration written before the document. `SKILL.md` and `references/artifacts.md` no longer ask for a stage line before the first body write; `references/runtime.md` documents the gate, its event wiring, and that it was measured against Claude Code 2.1.282.

### Compatibility

- **In-flight tasks are affected.** A task whose documents were written before this release has no release record for any stage, so `approve` fails closed for it and names the escape hatch. Declare each stage with `hooks/task unaided <stage> --considered "<concept class>"`, or re-run the phase with a capability invoked. Already-approved Plans are not re-validated.
- **Claude Code only.** `hooks-codex.json`, `hooks-codebuddy.json`, and `hooks-dsh.json` are untouched and carry no gate. A host without a tool-call hook runs the same flow unchanged — the gate is an enforcement, not a step.
- **The installation procedure is unchanged.** The same six files carry the version literal, the marketplace entry still names a tag and the commit it resolves to, and no host gains a runtime dependency. What changed is the wiring: on Claude Code the plugin now also registers a capture on `PostToolUse` and a gate on `PreToolUse`. The gate may only deny, never approve, and it never writes a core document. Both hooks are complete no-ops outside an active task directory, which they must be: hooks installed in `~/.claude/settings.json` are machine-global and fire in every concurrent session and unrelated repository.

### Verification

- `bash hooks/smoke-test` — new sections cover `json-field` (including a spoofing attempt through `Skill`'s free-form `args`), the capture hook's boundaries, the gate's allow/deny matrix and per-stage freshness, and approve's reconciliation. The rewritten approve section is proven to have teeth by running it against the pre-change hook, where it fails on exactly the new assertion. The no-interpreter section now drives both new hooks, and the Windows suite drives the gate and the escape hatch through `run-hook.cmd` on a repository path containing a space and Chinese characters. The CI matrix is green on all three platforms (PR #57, run 36438913953).
- `bash hooks/release-check .` — `STATUS: pass`.
- `quick_validate.py skills/taskflow` — Skill is valid!
- `git diff --check` — clean.
- The exact `command` strings in `hooks/hooks.json` were executed with synthetic events (deny → record → allow), so the wiring is covered and not only the scripts.
- **The full suite cannot run on the Windows/MSYS host this was developed on**: it aborts in the no-interpreter section, and the unmodified base fails in the same place. `smoke (macos-latest)` is therefore what adjudicates the bash 3.2 + BSD userland floor, and it passed. End-to-end behaviour in a live session is verified by the recipe in the task Plan after this release, because a repository edit does not reach an installed plugin until a release and reinstall.

### Known limitations

- **`Agent` and `mcp__.*` matching is inferred, not measured.** The hook contract was probed against Claude Code 2.1.282 for `Skill` (it fires both events and carries `tool_input.skill`); that the other two reach `PostToolUse` the same way follows from the same lifecycle. The wiring is executed, but the host's matcher behaviour is not observable from the repository.
- **A leading UTF-8 BOM makes both hooks no-op** (fail-open). Measured to come from PowerShell piping a string into a native command, not from a host event, and `session-start` shares the same parser — so stripping it is a repo-wide decision rather than a local fix.
- **`Bash` can still write the evidence store.** v1 refuses a direct `Write`/`Edit` to it as a discipline-level guard; closing the `Bash` path would need signing, deliberately out of scope. `reference/index.md` is not gated either — v1 covers the three stage documents.
- The three new hooks are recorded in Git as `100644`, not `100755` like most of `hooks/`. Nothing executes them directly — `run-hook.cmd` calls `bash <script>` — so the release is unaffected, and `hooks/release-version` is already `100644`. Normalizing the modes is a follow-up.
- Pre-existing: `bash hooks/repository-check .` still reports the orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/`; it does so on the previous release too.

## [1.1.0] — 2026-09-24

### Added

- **Personal rules live in a single `TaskFlowDocs/repository-docs/personal.md` (PR #55).** Each rule is its own section with its own `Scope`. `hooks/repository-docs-context` catalogs only that file as `personal-rule` and never merges it into `Read authoritative sources:`. Sibling `*.md` files beside `index.md` are not personal rules. The index `## Personal rules` section always names `personal.md`, states origin (local-only, never committed) and purpose (cannot override repository documents), and marks the file present or not present. Skill, artifacts, and both READMEs describe appending a section rather than creating a new sibling file.
- **Stage-gated capability records on PRD / Spec / Plan (PR #56).** Invoke a matching capability **when each document starts** (not after a draft) and append a stage-tagged line to the Plan’s `## Skills / Tools Used`: `[PRD]`, `[Spec]`, or `[Plan]`. `hooks/task approve` requires `[PRD]`+`[Plan]` always and `[Spec]` when `spec.md` exists; a missing or invalid stage fails closed before Approval is written, naming the stage. Validation is shape-only — any capability id, no product allowlist. Large-task Unaided stages must put a phase-table concept class in `considered:`. Skill and artifacts document the pre-write rule and foreign-output fold by kind (requirements → `prd.md`, design → `spec.md`, breakdown → `plan.md` Steps).

### Fixed

- Smoke fixtures for the stage gate pass multiline Skills bodies through the environment so BSD awk on macOS does not reject newlines in `-v` values (macos-latest CI).

### Compatibility

- **Personal.md is additive for empty catalogs.** Repositories with no personal rules only see richer standing prose in the index. Any existing sibling personal `*.md` files stop being cataloged; move their content into `personal.md` sections (local-only; never committed).
- **`task approve` now rejects Plans whose Skills section is empty or missing a required stage.** Existing already-approved Plans are not re-validated. Plans awaiting a first approve must carry stage-tagged lines (or are blocked until they do).
- **No runtime or installation change.** Hook floor (POSIX shell + awk), plugin wiring, and host manifest shape are unchanged from 1.0.9.

### Known limitations

- Temporal order (invoke truly before the first byte of `prd.md`) is Skill discipline plus the stage record, not a filesystem watcher.
- Stage lines can still be tokenized at approve time.
- `bash hooks/repository-check .` may still exit `2` for the pre-existing orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/` (no Todo entry in history).

## [1.0.9] — 2026-09-23

### Added

- `hooks/task approve <task-id> [approver]` — records an approval the user has already given into the Plan's five-field `## Approval` block (Status, approver defaulting to `user`, `date '+%Y-%m-%d %H:%M %z'`, plan Task version, and `PRD / Spec / Plan` scope from the core documents that exist). It only transcribes; it never invents consent, is not gated by `require_approval`, and leaves `> Status:`, Todo, and Git alone. The Skill now points at this command after the user approves; hand-editing the five lines is the fallback when the hook is unavailable.
- `hooks/repository-check` reports **orphan task directories**: every `TaskFlowDocs/<id>/` and `TaskFlowDocs/achieved/<id>/` that has `prd.md` or `plan.md` but no backticked `- Task:` line in `todo.md`. Orphans set `needs` (exit 2). The report is read-only — it never deletes or rewrites. Uncommitted-artifact lines stay needs-neutral.
- `hooks/release-version X.Y.Z` — writes the four host manifests and every README `plugin list` sample in one call after the `CHANGELOG.md` section exists; it never tags or pushes. Release overhead work landed in PR #47.

### Fixed

- **`task complete` / `hooks/archive` is fail-safe.** `complete` runs every preflight (including archive's own preconditions) before any `docstatus` write, and rolls both documents back to their prior `> Status:` if archive fails — no more half-archived tasks with `completed` docs beside an active directory. On success `archive` prints the exact `git add` lines for the moved paths and states that the commit belongs on the **current** branch (the task worktree branch), still without invoking Git. The Todo rewrite remains limited to Status / Task / Next action (PR #51).
- **`hooks/merge-todo` treats `## Removed` as a deletion.** A tombstone now matches its live entry by the first whitespace token of `- ID:`, deletion wins over a lone live copy, and dual-changed Removed sections union by ID instead of conflicting. `hooks/todo-check`'s `ids_at` uses the same token so an authorized removal is not a false drop (PR #50).
- `hooks/task intake` inserts at the top of `## Items` (skipping blanks and the template comment), else before `## Removed`, else EOF — not always at end of file, which could land a new entry inside `## Removed` (PR #48).
- `hooks/task get` prints every non-blank line of an entry body, so indented Notes continuations are no longer silently dropped (PR #49).
- `hooks/version` reset always emits the same five-line Approval block `hooks/task` promote writes, in order, and **inserts** a missing `- Status:` instead of refusing. The Skill's human record snippet now includes `- Status: approved` (PR #52).
- **Windows worktree detection.** `hooks/task` reads Git's absolute git dir (`--absolute-git-dir`), so a drive-letter path (`D:/…`) is no longer treated as relative to the repository root and worktrees are no longer judged to be the base tree (PR #45).
- `hooks/repository-docs` reads the catalog index by header name rather than by column count (PR #46).

### Compatibility

- **No runtime or installation change.** The hook set floor (POSIX shell + awk), the plugin wiring, and the host manifests' shape are unchanged from 1.0.8; updating needs no migration and no dependency installation.
- **`task approve` is a new subcommand**, not a gate change. `require_approval` still greps `- Status: approved`, `- Approved version:`, and a non-`pending` approver; existing Plans keep working.
- **Orphan reporting can turn a previously `pass` `repository-check` into exit 2** when a directory has no Todo reference. That is intentional (a lost record is actionable). This repository's tree carries one known historical orphan under `achieved/` until a human records the missing Todo entry — see Known limitations.
- **A release is two commits by construction.** The marketplace pin names a commit that cannot exist before the tag does; Claude Code verifies the pin as `sha_pin_mismatch` on mismatch and clones by the pinned commit, not the tag.

### Known limitations

- `bash hooks/repository-check .` on this repository may exit `2` solely because of `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/`, which never had a Todo entry in history. Fixing that is a data decision (extra Todo line or deliberate acceptance), not a code defect of this release.
- Reverse direction (a Todo `Task:` pointing at a missing directory) is not asserted in this release; it was measured empty when the orphan check was designed and is deferred.

### Verification

- `bash hooks/smoke-test` — `ALL SMOKE PASSED` on the release working tree (2026-09-23).
- `bash hooks/release-check .` — `STATUS: pass` before the tag/pin step (version literals aligned; marketplace still names `v1.0.8` until the atomic pin push). Re-run after the pin is required by `RELEASE.md` step 6.
- `bash hooks/repository-check .` — `STATUS: needs-user-input` (exit 2) solely because of the known orphan `TaskFlowDocs/achieved/2026-09-10-repository-document-placement/` (see Known limitations). Not claimed as a pass.
- `python3 /home/hk/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/taskflow` — Skill is valid.
- `git diff --check` — clean.

## [1.0.8] — 2026-09-19

### Added

- **DeepSeek Harness (dsh) support.** The repository root is now a dsh plugin package (`package.json` with `dsh.bundle.patch`), so `dsh plugin --profile <name> add dsh-taskflow` installs the skill and the SessionStart hook with no hand-written profile YAML. `dsh/index.js` mounts `@deepseek-ai/dsh-skill-filesystem` over the repository's own `skills/` and `@deepseek-ai/dsh-hooks-claude-code` over `hooks/hooks-dsh.json`, both of dsh's own packages rather than copies of them. The new wiring file sets `CLAUDE_PLUGIN_ROOT` on the command line because dsh's bridge substitutes that variable inside the command string but does not export it, and `hooks/session-start` chooses its output shape from the environment — without the prefix the hook's context is discarded silently. `hooks/release-check` now compares the dsh bundle manifest's version with the other three, and `hooks/smoke-test` runs the dsh wiring command the way dsh runs it.
- `hooks/task remove <todo-id> <reason>` — records the ID in a `## Removed` section and deletes the entry in the same write, so the intent is stated before the entry disappears. An entry whose `Task:` is not `Not promoted.` is refused, because deleting it would leave its task directory with no Todo record; unknown IDs and empty reasons are refused before anything is written.

### Fixed

- **`todo-merge-audit` failed on an authorized deletion.** `hooks/todo-check` reports any `- ID:` a merge commit's parent held and the result does not, which is exactly the failure it exists to catch — so it could not tell an authorized removal from a merge that lost an entry, and the release-workflow change tripped it on a deletion the owner had approved. `hooks/todo-check` now subtracts the IDs a commit records in `## Removed`, and behaves exactly as before when no record is present.
- `hooks/task remove` wrote its `## Removed` section between the header and the status flow, where it displaced the preamble a reader starts from. It now lands below the preamble. Found by running the command against the live `todo.md` rather than a fixture: the fixture had no preamble to expose it.

### Compatibility

- **A release no longer goes through TaskFlow.** `RELEASE.md` is the whole procedure and runs directly on the base checkout: no Todo item, no task directory, no branch, and no PRD, Spec, or Plan — the task workflow plans work that does not exist yet, and a release ships what is already merged. Its record is this `CHANGELOG.md` section and the GitHub Release body, and the approval gate moves with the procedure: the release owner approves the release commit before `RELEASE.md`'s step 5 pushes. A release that also changes the plugin is ordinary development work and still takes the full path. Nothing about installation changes.
- **dsh is the fourth host, and it installs outside the marketplaces.** `dsh plugin --profile <name> add dsh-taskflow` reads `dsh.bundle.patch` from the package manifest; there is no dsh catalog, so the two marketplace pins do not describe it. `hooks/release-check` compares its version with the other three manifests, and it carries no cachebuster because dsh installs through pnpm rather than a host-side plugin cache.
- **No change to the hook set or the other three hosts.** `hooks/session-start` is byte-identical, and `hooks/hooks.json`, `hooks-codex.json`, and `hooks-codebuddy.json` are untouched. The dsh wiring adapts to the shared script rather than the reverse.
- **A release is two commits by construction.** The marketplace pin names a commit that cannot exist before the tag does, so the pin lands as a second commit after the tag. Claude Code verifies the pin at install time and refuses a mismatch as `sha_pin_mismatch`; it clones by the pinned commit rather than by the tag, which is what keeps an installation on the reviewed release if the tag is ever moved.

### Verification

- `bash hooks/smoke-test` — passed on Ubuntu, macOS, and Windows GitHub Actions runners.
- `bash hooks/release-check .` — passed, over four manifests.
- `python3 evals/runner.py` — passed.
- TaskFlow Skill validator — passed.
- The dsh host was verified against an installed dsh 0.1.5-rc.2 at three layers: `dsh --profile <name> --dump-config` composited the TaskFlow row at exit 0; booting that profile listed exactly one skill, `taskflow`, from the provider the plugin registers; and dsh's own `matchesMatcher` and `parseHookOutput` accepted the shipped hook's matcher and read its real stdout back as SessionStart context, with negative controls. A live model turn and Windows were not exercised for this host.

## [1.0.7] — 2026-09-19

### Added

- `hooks/task next <todo-id> <next-action> [notes]` — writes a Todo entry's `- Next action:` and `- Updated:` in one call, and appends `notes` at the end of the entry's Notes block. The fields it writes are templated from state the Agent already has, so writing them by hand only bought a full read of `TaskFlowDocs/todo.md` to change two lines. Missing fields are added rather than failing the write, matching `hooks/archive`.
- `hooks/task get <todo-id>` — prints one entry's field lines verbatim, so confirming an entry's state no longer means reading every entry. It is the read half of the same trade `task next` makes on the write side.
- `hooks/repository-check` — a read-only readiness summary: missing baseline governance documents and ambiguous branch/remote information are reported as `needs-user-input`, and any task artifact left uncommitted in the checkout is named. Opt-in; it is not attached to automatic hooks.
- A conflict rule in `skills/taskflow/SKILL.md`: when a merge or rebase the Agent runs hits a conflict, stop and put both sides in front of the user, who decides what to keep; the decision is recorded in the task `plan.md` before continuing. An automatic merge needs no action, and a conflict on a pull request merged in a hosting web UI is explicitly outside the rule.

### Fixed

- **The Claude Code SessionStart hook failed on every Unix installation.** `hooks/hooks.json` invokes `hooks/run-hook.cmd` as a bare path, but the file was recorded in Git without its executable bit, so the host failed each session with `Permission denied` (exit 126) — a configured hook that could not run, and no plugin feature behind it. `hooks/*` and `tools/fixture-compare` now carry the executable bit in the index. **This is the reason to update from 1.0.6.**
- `README.zh-CN.md` said the release check compares "two plugin manifests" where `hooks/release-check` compares three. The count had been corrected once before, and a later conflict resolution reverted it — two sides that both read as valid Chinese, differing only in the number.
- The awk program in `hooks/task` could be broken by an apostrophe in a comment: macOS ships bash 3.2, whose parser rejects that shape inside a heredoc that is itself inside a command substitution, and it reports the failure against the end of the substitution rather than the comment.

### Compatibility

- **No runtime or installation change.** The hook set, the plugin wiring, and the POSIX-shell-plus-awk floor are unchanged from 1.0.6; updating an existing installation needs no migration and no dependency installation.
- **`task next` and `task get` are additions, not changes.** They are new explicit subcommands; the existing `intake` / `promote` / `state` / `progress` / `complete` lifecycle is unchanged, and a task that never calls them behaves exactly as before.
- **The conflict rule hands control back to the user.** On a conflict you decide which side to keep, so a merge that hits one stops and waits. Only merges the Agent runs are covered; a pull request resolved in a hosting web UI is not.
- **A release is two commits by construction.** The marketplace pin names a commit that cannot exist before the tag does, so the pin lands as a second commit after the tag. Claude Code verifies the pin at install time and refuses a mismatch as `sha_pin_mismatch`; it clones by the pinned commit rather than by the tag, which is what keeps an installation on the reviewed release if the tag is ever moved.

### Verification

- `bash hooks/smoke-test` — passed on Ubuntu, macOS, and Windows GitHub Actions runners.
- `bash hooks/release-check .` — passed.
- `python3 evals/runner.py` — passed.
- TaskFlow Skill validator — passed.

## [1.0.6] — 2026-09-17

### Added

- CodeBuddy as a third host: `.codebuddy-plugin/plugin.json` and `.codebuddy-plugin/marketplace.json`, installable through the CodeBuddy Code CLI (`codebuddy plugin marketplace add` then `codebuddy plugin install`), and `hooks/hooks-codebuddy.json` wiring `SessionStart` through `${CODEBUDDY_PLUGIN_ROOT}`. The CodeBuddy IDE client does not implement these commands, so the plugin is exercised through the CLI.
- `hooks/todo-check` — reports a Todo entry a merge dropped, by comparing every `- ID:` a merge commit's parents held against the result. A hosted-platform merge runs server-side where the merge driver cannot go, so the check runs after the fact; its range form audits every merge in a push, and the `todo-merge-audit` CI job runs it on every push to `main` and on every pull request.
- `hooks/release-check` — compares the version literals a release has to move (both plugin manifests, the newest `CHANGELOG.md` section, the `claude plugin list` sample in each README) and confirms each marketplace `ref` resolves to the commit its `sha` names. The `release` CI job runs it on every change, so a README sample or CHANGELOG section left on the previous version is caught at the commit that left it rather than at the next release.
- `RELEASE.md` records why a release is two commits, and its validation checklist now carries `hooks/release-check` in place of the inline Python manifest dump.

### Fixed

- `hooks/release-check` reads each catalog's pin from inside its `source` object instead of scanning the whole file, so a second entry carrying `ref`/`sha` can no longer displace the value being checked, and it validates the `X.Y.Z` shape of all three manifests rather than only the one without a cachebuster suffix.
- `hooks/archive` clears the Todo item's `Next action` to `None — completed and archived.` instead of leaving the pre-completion action in place. `promote` writes an action that is only true before completion, so every archived entry claimed outstanding work; the archive transaction now asserts the field was cleared.

### Compatibility

- **No runtime or installation change.** The runtime floor, the hook set, and the plugin wiring are unchanged from 1.0.5; updating an existing installation needs no migration or dependency installation.
- **CodeBuddy is CLI-only.** The CodeBuddy IDE client does not implement `plugin` subcommands, so the plugin is installed and validated through the CodeBuddy Code CLI.
- **A release is two commits by construction.** The marketplace pin names a commit that cannot exist before the tag does, so the pin lands as a second commit after the tag. Claude Code verifies the pin at install time and refuses a mismatch as `sha_pin_mismatch`; it clones by the pinned commit rather than by the tag, which is what keeps an installation on the reviewed release if the tag is ever moved.
- This is the first release that carries `hooks/release-check` and the archive `Next action` rule, so it is the first release either one governs.

### Verification

- `bash hooks/smoke-test` — passed on Ubuntu, macOS, and Windows GitHub Actions runners.
- `bash hooks/release-check .` — passed.
- `python3 evals/runner.py` — passed.
- TaskFlow Skill validator — passed.

## [1.0.5] — 2026-09-15

### Added

- A Git merge driver for `TaskFlowDocs/todo.md`, installed into the clone by `SessionStart`, so two task branches merge Todo by entry instead of by line.
- Deterministic Todo IDs derived from the goal (`TF-<yyyymmdd>-<6 hex>`), replacing the `TF-<date>-<max+1>` counter that made two branches cut from one base allocate the same ID.
- Session ids recorded in the selected task's `sessions.md`, and the macOS CI runner added to the hooks matrix.
- `CONTRIBUTING.md` working-branch rules and repository-documents guidance for personal rules.

### Fixed

- **Hooks no longer need a Python interpreter at all.** `hooks/python-runtime` and `TASKFLOW_PYTHON` are gone; every hook is POSIX shell with `awk` and `sed` at the bash 3.2 + BSD userland level.
- macOS portability: `sed`/`grep` patterns that relied on GNU-only `\|` and `\{n\}` no longer fail silently or vacuously, and the hooks parse under the bash 3.2 that macOS ships.
- `hooks/version` no longer archives a tracked document that has uncommitted changes, which had made `old/vN/` record the text that replaced the version instead of the version itself.
- `task progress` and `task complete` now require the same recorded approval as `task state in_progress`; previously an unapproved task could be completed step by step and archived.
- Windows launcher argument forwarding, and the repository-document index path and concurrency protections carried over from 1.0.4.

### Compatibility

- **The runtime floor dropped.** No interpreter needs to be located, validated, or version-matched; a missing, shimmed, or wrong-major-version Python is no longer a failure mode. Windows still requires Git for Windows Bash, and there is still exactly one implementation of each hook.
- **Todo IDs change shape for new entries.** Existing entries keep their numeric suffix; only new intake uses the derived six-hex-digit form.
- **The Todo merge driver applies to local merges only.** A pull request merged in a hosting web UI runs server-side and does not run a custom driver, so that path still produces an ordinary content conflict. `skills/taskflow/references/runtime.md` states this.
- Updating an existing installation needs no migration or dependency installation.

### Verification

- `bash hooks/smoke-test` — passed on Ubuntu, macOS, and Windows GitHub Actions runners.
- `python3 evals/runner.py` — passed.
- TaskFlow Skill validator — passed.
- Every hook parses under a real `bash:3.2` container.

## [1.0.4] — 2026-09-13

### Added

- Current-task-first SessionStart context with explicit verbose mode.
- SessionStart event JSON routing using `cwd`, event filtering, and safe malformed-input diagnostics.
- Linux and Windows GitHub Actions coverage for TaskFlow hooks.

### Fixed

- Windows launcher forwarding for more than nine arguments, spaces, and Unicode values.
- Repository-document index path traversal validation, malformed-row preservation, and concurrent-write protection.
- Explicit Python 3 runtime discovery and Microsoft Store alias diagnostics.

### Compatibility

- Runtime behavior remains backward-compatible; hooks continue to use Git Bash on Windows and Python 3 for Markdown lifecycle operations.
- No migration or dependency installation is required for existing installations.

### Verification

- `bash hooks/smoke-test` — passed.
- Linux and Windows GitHub Actions matrix — passed.
- TaskFlow Skill validator — passed.
