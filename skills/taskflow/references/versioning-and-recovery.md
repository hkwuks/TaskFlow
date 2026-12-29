# Task versioning and recovery

Read this reference when a design/requirement boundary changes, when design documents are not stored in Git, or when an old proposal must be inspected or restored.

## Version levels

- **Work revision:** wording, an implementation approach within the approved design, progress, a checklist or verification-result update, or any other change that does not alter an approved goal, requirement, acceptance criterion, scope, or contract. Record it in the Plan's change log. Keep the current Task version.
- **Task version:** a material change to an approved goal, scope, acceptance, architecture, interface/data contract, compatibility decision, risk decision, or standard. Increment `vN` and archive the superseded version.
- **Git history:** mechanical history within a Task version. It is not a replacement for the semantic Task version.

The classification decision belongs to `SKILL.md` (User-change trigger and Phase 5 Build). `plan.md` owns the Task version; existing `prd.md` and `spec.md` repeat it for readability. A small task without `spec.md` does not create one just for synchronization. Work revisions should update `Last updated` and append a line to the Plan's change log without incrementing the Task version.

## Supersession and recovery

The current task documents remain at the task root. On v1 -> v2, the current
Plan records the transition under `## Version History`. Each selected old
document is recovered from the recorded Git commit when available; otherwise
it is copied to `old/v1/`. No new `version.md` is written.

For Git tasks, `task promote` records the starting commit. `version`,
`task complete`, and `archive` verify the baseline and refuse outstanding
changes outside the current task directory and Todo. Ignored files are not
checked. Do not stage or discard unrelated work to satisfy the check. Record
the relevant commit or range in the current Plan when Git history supplies
the recovery source. Make focused commits as the change warrants before ending
a version, without empty commits for task-record-only changes. The baseline is
local Git metadata; a lost baseline or rewritten history cannot be silently
reconstructed. A squash or rebase may change individual commits. Inspect a
recorded Plan with `git show <commit>:<task-path-at-that-commit>/plan.md`;
the old path can differ from its later archived location.

When task documents are not stored in Git, preserve a recoverable copy of
each changed document in `old/vN/`, including the old Plan. Verify the copy
before proceeding. If patches are used for additional history, record their
source and target versions, base path, creation time, restore root, apply order
and verification. Patch only task-maintained Markdown, not external files or
binaries. Use a complete baseline when no other recoverable version exists;
add a full snapshot when a patch chain becomes costly to restore. Verify with
a diff or checksum. Restore only to a new temporary directory, never over the
current task root. Existing archive files are not rewritten.

## Version transition

1. Record the previous Git commit for recoverable core documents and archive
   copies of selected documents that Git cannot recover, including the Plan.
2. Update the retained root documents to the next version; reset approval.
3. In the current Plan's `## Version History`, complete the new
   `### v1 -> v2` entry with a short account in the user's language.
4. Compare the old and current documents. Preserve still-valid requirements,
   decisions and completed work, explain removed or deferred commitments and
   identify which verification remains valid or must be repeated.
5. Check that all existing core documents agree on the new version, review the
   updated Plan and obtain approval before implementation.

If interrupted, retain the old version and mark the task blocked; do not leave
mixed task versions.

For example:

```markdown
## Version History

### v1 -> v2

- Previous Git commit: <full commit hash when available>
- Reason: The user chose command help instead of the interactive menu.
- Changed: Remove the menus and report missing arguments.
- Retained: Help commands, write confirmation, backup and conflict protection.
- Verification: Re-run the menu and conflict tests and the safety regression.
- Previous documents: old/v1/prd.md and old/v1/plan.md.
```

The version command inserts a pending entry. Approval checks that the entry
for the current transition has been filled in; it cannot decide whether the
summary faithfully covers the old commitments. The Agent and user review
that meaning. While an inherited Plan is awaiting approval, revise it in
place rather than opening another version.

## Safe completion and reopening

The archive transaction is defined in `SKILL.md` (Complete and archive); this reference covers recovery and the reopen path. Before reading a full archived document set, stage the retrieval: read the current `plan.md` version history first, then read the full set only when the current documents or a version summary require it.

The achieved directory is read-only history. When a later Todo item belongs to an achieved deliverable, move the complete directory back to `TaskFlowDocs/<task-id>/` and follow the `SKILL.md` reopen path (record the Todo source/reopen reason, then the atomic version transition and approval gate) before changing it. Create a new related task only for a new independently releasable outcome with independent acceptance criteria, or different owner/accountability.

After moving the directory, update known cross-task references and the task artifact path in `sessions.md`. Keep the code working directory separate from the task artifact directory because only the latter changes during archive.
