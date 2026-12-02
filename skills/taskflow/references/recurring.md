# Recurring research

Keep an approved research question in one TaskFlow task. Each observation window belongs to that same task and version. Write only shareable results and evidence references. Keep raw personal data in the research project's private storage.

## Manual observations

### Calculate due windows from an approved Plan

Add this section during planning when a study has a fixed schedule. Use the absolute execution checkout and a stable host binding chosen for the schedule. The research entry names the project's script or method and is presented to the Agent as data.

```markdown
## Research Schedule

- First day: 2026-12-07
- Last day: 2027-02-28
- Frequency: weekly
- Week ends: friday
- Time zone: Asia/Shanghai
- Close time: 18:00
- Execution checkout: /absolute/task-checkout
- Dispatch target: codex:research-review
- Research entry: reference/observation-method.md
- History: review
```

Choose `weekly` for Monday–Sunday, `weekly` with `Week ends: friday` for Monday–Friday, or `monthly` for calendar months. The first and last windows are clipped to the study dates. A window is due from its final day's close time. A project can mark holidays and other non-observation dates verified after checking its calendar. The timestamp argument is wall-clock time in the exact named Plan zone. Obtain local time with the host's time zone facilities and pass it with the zone label.

```bash
bash <hooks>/task-run due TODO vN 2027-01-03T18:05 Asia/Shanghai
bash <hooks>/task-run claim TODO vN 2026-12-28..2027-01-01 --at 2027-01-03T18:05 Asia/Shanghai
```

Each window row contains status, window, gaps, historical disposition and visible holder. Process `partial`, `missed` and `due` rows in that order. Skip `occupied` and `review` while continuing other eligible windows. If one window's data is incomplete, save its verified portion and continue. The checkout reports leases it can see locally. `History: review` holds older results for an explicit decision, `History: carry vN` uses results accepted from that earlier version, and `History: recompute` approves a new run. After a wake-up's last write, release its session via `bash <hooks>/worktree-owner release --root .`.

### Claim, save and recover a window

Run these commands from the designated linked task checkout. Read-only queries also work in a synchronized clone or on an archived task. Use your actual local Todo ID, or the local reference created when promoting a remote Issue.

```bash
bash <hooks>/task-run claim TF-20261201-abcdef v1 2026-12-01..2026-12-07
bash <hooks>/task-run save TF-20261201-abcdef v1 2026-12-01..2026-12-07 <receipt> partial 2026-12-01,2026-12-04..2026-12-07 "No signal on verified days" weekly-report
bash <hooks>/task-run list TF-20261201-abcdef v1
```

A successful claim returns a tab-separated status, receipt, and previous state. Use the receipt from this claim when saving. A save ends the claim. On the next call, claim the same window and supply the newly verified dates. The hook merges them with previous coverage and computes the remaining gaps. Use `-` for an empty set. Record partial progress while an outcome is pending, even if every day has data. A complete window requires full coverage. Dates use the project's chosen calendar and time zone. Count a non-working day as verified once its calendar status is known.

`list` reports the latest checkpoint for each window, with pending windows first. `show TODO vN FROM..TO` prints the revision history for one window. Each tab-separated row contains version, window, state, covered dates, remaining gaps, a single-line result and a shareable evidence reference. Commit the files under `TaskFlowDocs/<task>/runs/<version>/` to share them. Gaps from earlier windows are filled by saving those same windows. Process newly available windows in the same pass.

A completed claim returns the existing result. A busy claim reports the current holder and observed receipt. Investigate an interrupted run before taking it over. After confirming that holder has stopped, use `task-run recover TODO vN FROM..TO observed-receipt`. Recovery replaces the receipt so an older worker cannot publish a different result. A saved result takes precedence over an interrupted claim. Release the session's worktree membership after its last write. Independent clones can read committed results; direct all writers for a given task to the same execution checkout.

## Scheduled dispatch

After the user requests a schedule, bind its prompt to the absolute execution checkout, exact Todo, approved version, time zone, cadence and window rule. Pass the same window on retries. The Agent reads the current Plan and latest results at each wake-up. The host owns the schedule and the research project owns collection and evidence.

```bash
bash <hooks>/task-dispatch "/absolute/task-checkout" TF-20261201-abcdef v1 2026-12-01..2026-12-07
```

A successful `claimed` result authorizes the holder to collect data and call `task-run save` in that same checkout. A `complete` result returns the existing outcome. Exit 3 reports a busy, stale, unavailable or closed task. A scheduler may retry a transient busy lock. An occupied claim needs its current holder to finish or an explicitly verified handoff. Inspect the reason before retrying. Use a distinct session ID per independent writer when the host supplies none. Saving a partial result leaves a durable checkpoint for a later round.

For Plans with a Research Schedule, the wake-up projects work for its bound target. A periodic follow-up can inspect an exact Todo or its explicitly related children.

```bash
bash <hooks>/task-dispatch "/absolute/task-checkout" TODO vN --at 2027-01-03T18:05 Asia/Shanghai --target codex:research-review
bash <hooks>/task-dispatch "/absolute/parent-checkout" PARENT-TODO vN --children 2027-01-03T18:05 Asia/Shanghai --target codex:research-review
bash <hooks>/task-children PARENT-TODO --at 2027-01-03T18:05 Asia/Shanghai
```

The returned windows use the same manual claim, save and recover commands. In the parent view an `eligible` row identifies the child Todo, version, checkout and research entry. Other child errors may appear in the same result with exit 3. Process eligible children even when another child needs attention. A reopened live parent takes precedence over archived snapshots. Identical archives can be shared, and identical live copies can resolve to a uniquely named parent branch. Record an absolute `- Parent checkout: <path>` under the child's `## Related Tasks` to bind a verified linked checkout. Conflicting current copies or a stale version block the operation. If the parent changes during an observation, review the new basis and recover the claim before publishing.

At the final deadline the `study` row distinguishes outstanding work from readiness for owner review. The `host` row reflects the last closeout receipt. After the actual host action, record its shareable receipt using `task-run closeout TODO vN LOCAL-TIME ZONE paused|ended|failed EVIDENCE-REF`. The host's state can be checked independently through its controls. A terminal receipt disables host dispatch for that version. Outstanding approved windows can still be resolved manually.

### Codex example

When the user asks to enable a schedule, use the host's automation action to create it, or update the matching existing schedule when changing it. Record the confirmed destination and schedule identity in the research Plan. If registration fails, report the host's result and keep the manual entry point available. A TaskFlow claim or a local collection process alone does not register a schedule.

Use a recurring follow-up in the research chat to retain its context. A standalone project schedule can use the same prompt. Select an execution environment with access to the designated checkout. Test the prompt manually before enabling the schedule. Codex supports scheduled prompts that invoke skills. [Codex scheduled tasks](https://developers.openai.com/codex/app/automations)

Replace the placeholders when binding the schedule. A weekly research prompt can say:

> For an approved Research Schedule, compute the local check time in the approved zone, use task-dispatch with the bound target, and process all eligible windows with the approved research method. Report any windows awaiting data or recovery. Release your worktree membership once its writes are finished. If the study is ready for owner review, report the evidence and record the actual host closeout receipt after the host action.

For tasks that use an explicit observation window, a weekly prompt can say:

> Use `$taskflow` to continue Todo <ID>, approved version <vN>, in <absolute execution checkout>. Every Friday after market close in Asia/Shanghai, review the last fully closed Monday–Friday observation window. On a delayed wake-up, also process any omitted closed windows since the last run. Start from the Plan's first observation date if no checkpoints exist. Read the recorded gaps first and also handle newly available dates. Claim each window with task-dispatch before collection. Keep the same receipt through its save. Record only shareable results and evidence references. A completed window needs no new entry. If the version or checkout changes, report the mismatch. Release the session's worktree membership after its last write.

When the time-boxed study reaches its end, report the evidence for owner acceptance and pause or end the schedule through the host's normal controls.

If the execution host stopped during the short shared ledger transaction and every writer still reports a busy worktree, inspect the worktree's TaskFlow ledger lock and handoff state before recovery. Only resume after the interrupted transaction has been reconciled. A window receipt replaces an abandoned observation claim; it cannot clear another writer's live worktree lock.
