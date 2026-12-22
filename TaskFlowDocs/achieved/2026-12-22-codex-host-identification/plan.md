# Plan — Prevent Codex Desktop worktree relocation guidance from triggering in non-Deskto
> Task version: v1
> Status: completed

No spec required — small, self-contained task.

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: 根因调查; outcome: succeeded; incorporated: prd.md Background / Confirmed Facts.
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 顺序与验收; outcome: succeeded; incorporated: plan.md Step 1.
- [Test] Declared `agent-skills:test-driven-development` — purpose: 设计回归; outcome: succeeded; incorporated: plan.md Step 1.

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 从会话和共享提示定位错误触发链，形成约束。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 先回归再改提示与文档，保留迁移。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 1 — Implement and verify | 设计未确认宿主的负例和显式迁移正例。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 验证共享提示及入口。
- host-coverage/codex: Step 1 | 回放不明宿主及显式迁移。
- host-coverage/codebuddy: Step 1 | 验证共享提示及入口。
- host-coverage/dsh: Step 1 | 验证共享提示及入口。
- host-coverage/trae: Step 1 | 验证共享提示及入口。
- host-coverage/gemini: Step 1 | 验证共享提示适配。
- host-coverage/copilot: Step 1 | 验证手动工作流与入口。

## Preconditions

- 已阅读 TaskFlowDocs/repository-docs/index.md、LICENSE、CONTRIBUTING.md、CODE_STYLE.md；保留七宿主和现有工作树安全约束。
- 目标为 hkwuks/TaskFlow 的 origin/main；已合入最新基线。PR 按 `.github/pull_request_template.md` 填写目标、任务路径、范围、基线、检查及限制，并在提交前运行 assets check。

## Plan Review

- Verdict: sound
- Coverage: 覆盖不误触、显式迁移、宿主差异和回归。
- Verifiability: 检查七宿主夹具及允许的真实会话，未实测项目显式标记。
- Layer ownership: 提示层不猜宿主，现有迁移入口保持安全检查。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-22 17:03 +0800
- Approved version: v1
- Approved scope: PRD / Plan
- Approved repository checks: 62365d0cf0b4a33129b54fdf4d926d305e21c63b

## Steps

### Step 1 — Implement and verify

- Goal: 修复通用提示误触 Desktop 迁移。
- Dependencies: 已确认的用户方案。
- Files: hooks/prompt-reminder、skills/taskflow/SKILL.md、skills/taskflow/references/runtime.md、宿主回归。
- Implementation checklist:
  - [x] Implement the approved change.
  - [x] Run focused verification.
- Acceptance: 普通或未知宿主不强制迁移；显式需要迁移时原机制有效。
- Verification: 部署会话回放、七宿主夹具及工作树回归。
- Rollback: 撤回本步骤提示、文档和测试改动。
- Status: done

## Checkpoints

## Verification / Review

- GitHub Actions run https://github.com/hkwuks/TaskFlow/actions/runs/51019881327: Ubuntu、macOS 和 Windows smoke 均通过；evals、Todo 合并审计和 CI 复用检查通过。发布检查按影响范围跳过。
- 2026-12-22 Step 1: Host parity, Gemini package and Windows relocation integration passed

- 2026-12-22: `hooks/test-host-parity` 回归先因无条件 Desktop 指令失败，修复后通过。
- Windows `hooks/test-codex-relocate-integration.ps1` 通过，覆盖显式迁移、恢复及五个原有宿主的项目内创建；`hooks/test-gemini-package` 通过。
- `git diff --check` 通过。真实 Desktop 附件切换及 Copilot 真机写入事件仍未验证；宿主身份与门控仍需实际证据，不能依靠提示保证。
- host-coverage/claude-code: verified | reference/hosts.md
- host-coverage/codex: verified | reference/hosts.md
- host-coverage/codebuddy: verified | reference/hosts.md
- host-coverage/dsh: verified | reference/hosts.md
- host-coverage/trae: verified | reference/hosts.md
- host-coverage/gemini: verified | reference/hosts.md
- host-coverage/copilot: verified | reference/hosts.md

## Change Log

## Follow-ups

## Version History

- v1 — planning.
