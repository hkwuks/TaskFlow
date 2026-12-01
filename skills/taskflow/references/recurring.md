# Recurring research

Keep an approved research question in one TaskFlow task. Each observation window belongs to that same task and version. Write only shareable results and evidence references. Keep raw personal data in the research project's private storage.

## Manual observations

Run these commands from the designated linked task checkout. Read-only queries also work in a synchronized clone or on an archived task. Use your actual local Todo ID, or the local reference created when promoting a remote Issue.

```bash
bash <hooks>/task-run claim TF-20261201-abcdef v1 2026-12-01..2026-12-07
bash <hooks>/task-run save TF-20261201-abcdef v1 2026-12-01..2026-12-07 <receipt> partial 2026-12-01,2026-12-04..2026-12-07 "No signal on verified days" weekly-report
bash <hooks>/task-run list TF-20261201-abcdef v1
```

A successful claim returns a tab-separated status, receipt, and previous state. Use the receipt from this claim when saving. A save ends the claim. On the next call, claim the same window and supply the newly verified dates. The hook merges them with previous coverage and computes the remaining gaps. Use `-` for an empty set. Record partial progress while an outcome is pending, even if every day has data. A complete window requires full coverage. Dates use the project's chosen calendar and time zone. Count a non-working day as verified once its calendar status is known.

`list` reports the latest checkpoint for each window, with pending windows first. `show TODO vN FROM..TO` prints the revision history for one window. Each tab-separated row contains version, window, state, covered dates, remaining gaps, a single-line result and a shareable evidence reference. Commit the files under `TaskFlowDocs/<task>/runs/<version>/` to share them. Gaps from earlier windows are filled by saving those same windows. Process newly available windows in the same pass.

A completed claim returns the existing result. A busy claim reports the current holder and observed receipt. Investigate an interrupted run before taking it over. After confirming that holder has stopped, use `task-run recover TODO vN FROM..TO observed-receipt`. Recovery replaces the receipt so an older worker cannot publish a different result. A saved result takes precedence over an interrupted claim. Release the session's worktree membership after its last write. Independent clones can read committed results; direct all writers for a given task to the same execution checkout.
