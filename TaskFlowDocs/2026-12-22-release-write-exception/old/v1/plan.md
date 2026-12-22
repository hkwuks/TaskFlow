# Plan — 为 TaskFlow 基础工作区写前防护设计可验证的发布例外，避免
> Task version: v1
> Status: planning

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 根因和信任边界。
- [Spec] Declared `agent-skills:spec-driven-development` — 授权约束。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 分阶段验收。
- [Test] Declared `agent-skills:test-driven-development` — 授权和拒绝回归。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 区分发布授权和自报意图。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Invariants and Compatibility | 保留写前防护和授权边界。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 划分核验与回归。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 1 — Implement and verify | 覆盖未授权及混合写入。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 检查事件和拒绝回归。
- host-coverage/codex: Step 1 | 检查编辑与不支持 ask 的兜底。
- host-coverage/codebuddy: Step 1 | 检查事件适配。
- host-coverage/dsh: Step 1 | 检查桥接和适配。
- host-coverage/trae: Step 1 | 检查事件适配。
- host-coverage/gemini: Step 1 | 检查拒绝和兜底。
- host-coverage/copilot: Step 1 | 检查事件和无人值守限制。

## Preconditions

- 已阅读 `TaskFlowDocs/repository-docs/index.md`、`LICENSE`、`CONTRIBUTING.md`、`CODE_STYLE.md`；遵守七宿主覆盖和发布规程。
- 用户同意按仓库范围处理发布，不把 Agent 自报当作独立授权；无法验证时显式授权，发布提交须准确确认。

## Plan Review

- Verdict: sound
- Coverage: 发布范围、用户授权、拒绝、宿主差异和恢复。
- Verifiability: 合成事件回归与可用宿主实测分开记录。
- Layer ownership: 项目限定范围；宿主交互或用户许可提供授权；发布检查不变。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-22 20:33 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 0659c979f1f8fc75487929903cff2b07b9a17afb

## Steps

### Step 1 — Implement and verify

- Goal: 修复合法发布被基础工作区护栏误拦。
- Dependencies: 本会话用户对方案的同意。
- Files: 写入护栏、许可、宿主适配、文档与回归。
- Implementation checklist:
  - [x] 先覆盖授权、未经授权、混合目标、取消和并发的回归。
  - [x] 项目限定发布文件范围；仅可核验授权时放行，不支持时显式授权。
  - [x] 验证七宿主事件及发布流程，不扩大最终提交批准；真实宿主交互及 Codex 非文档限制见下。
- Acceptance: 发布准备受控完成；普通开发、删除、移动及未授权写入仍被拦截。
- Verification: 运行 hook 回归及仓库要求的测试，记录真机和夹具边界。
- Rollback: 撤销本任务实现及测试提交。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-22 Step 1: Focused regressions and PR CI passed; host and Codex limitations recorded.

- `hooks/test-release-write-gate`: passed on Windows Git Bash; tests scoped confirmation, unsupported hosts, mixed targets, deletion, invalid configuration, expiration and per-session intent.
- `hooks/test-base-document-permit`: passed on Windows Git Bash after the change; existing document permit remains single-use and user-issued.
- Windows PowerShell synthetic `Write` event against the ninth configured path and a CRLF release-file list: `ask` in 4.88 seconds; this is a local timing, not a host latency guarantee. Initial run exposed CRLF rejection and was corrected before this measurement.
- Skill creator `quick_validate.py skills/taskflow`: passed using the existing torch Python environment with `PYTHONUTF8=1`. The default Python lacked PyYAML and its Windows default encoding could not read the skill.
- Seven-host results below are synthetic event checks and documentation review, not seven live host approval tests. The local Windows smoke suite was stopped after its relocation integration test used a temporary Codex worktree outside the project; no `relocate-test-*` directory remained on inspection. The local Bash smoke started before the final edits and failed the no-interpreter fixture on Windows because the copied Git Bash executable could not load shared libraries.
- PR workflow [51069236080](https://github.com/hkwuks/TaskFlow/actions/runs/51069236080) passed on Ubuntu, Windows and macOS; macOS passed on its third attempt after two cancellations without a runner. The docs-only follow-up workflow [51080466424](https://github.com/hkwuks/TaskFlow/actions/runs/51080466424) verified and reused those results.
- The real v1.3.12 base-checkout release has not been performed. Codex still requires the existing user-issued document permit; other hosts were checked with simulated events, not live user dialogs. Exact release-commit approval remains required.
- host-coverage/claude-code: verified | reference/hosts.md
- host-coverage/codex: verified | reference/hosts.md
- host-coverage/codebuddy: verified | reference/hosts.md
- host-coverage/dsh: verified | reference/hosts.md
- host-coverage/trae: verified | reference/hosts.md
- host-coverage/gemini: verified | reference/hosts.md
- host-coverage/copilot: verified | reference/hosts.md

## Change Log

## Follow-ups

- Windows smoke's configured Codex hook launch checks ran with the real task checkout as cwd and left the synthetic `taskflow-smoke-writer` session in its ownership ledger. The test process was confirmed stopped and its own session released; isolate the launcher checks in a fixture checkout in a separate task. The real checkout was not eligible for reuse while it contained uncommitted task documents.

## Version History

- v1 — planning.
