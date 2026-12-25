# Plan — Correct trusted CI reuse for archived task follow-up commits
> Task version: v1
> Status: planning

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 依据 #184 的实际日志和提交确认两个失败条件。
- [Spec] Declared `agent-skills:debugging-and-error-recovery` — 划清可信作业证据和异常拒绝边界。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 排序复现、修复、回归与用户通知。
- [Test] Declared `agent-skills:test-driven-development` — 先复现真实状态与路径，再验证正反例。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 从真实日志识别状态与分类器两处拒绝并确定修复要求。
- [Spec] `agent-skills:debugging-and-error-recovery` | spec.md#Interfaces, Data Flow, and Contracts | 区分归档识别与 CI 可信作业检查。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 组织修复和验证。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 明确真实案例与拒绝场景回归。

## Preconditions

## Plan Review

- Verdict: sound
- Coverage: 覆盖 CI 复用边界、工作树交接及七宿主共用入口。
- Verifiability: 实际提交回放与异常反例均可重复。
- Layer ownership: 仓库 CI、TaskFlow hooks 和运行指引。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 共享交接入口回归。
- host-coverage/codex: Step 1 | 共享交接入口回归。
- host-coverage/codebuddy: Step 1 | 共享交接入口回归。
- host-coverage/dsh: Step 1 | 共享交接入口回归。
- host-coverage/trae: Step 1 | 共享交接入口回归。
- host-coverage/gemini: Step 1 | 共享交接入口回归。
- host-coverage/copilot: Step 1 | 共享交接入口回归。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 检查 CI 复用单元测试和三平台 smoke。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-25 11:02 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 4aa029489e08e0d6788d29ede836449018c35d14

## Steps

### Step 1 — Implement and verify

- Goal: 修复两处复用拒绝并在成功交接时明确前后工作树。
- Dependencies: 用户对 CI 复用和工作树通知的要求，现有日志与 Git 记录。
- Files: tools/ci-reuse.py、tools/test-ci-reuse.py、hooks/reuse-worktree、hooks/test-reuse-worktree、TaskFlow 指引。
- Implementation checklist:
  - [x] Implement the approved change.
  - [x] Run focused verification.
- Acceptance: 真实归档识别正确，不可信来源仍拒绝；成功交接明确旧新名称及路径，失败不误报。
- Verification: 重放 PR #184、CI 复用正反例、工作树交接夹具与多宿主回归。
- Rollback: 回退本次逻辑及对应提示文档。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-25 Step 1: Local regression passed; live GitHub CI and real agent interactions not yet verified

- Windows Git Bash：`hooks/test-reuse-worktree` 完整通过，含直接交接、恢复、自动复用的新旧路径及失败不误报；首次失败是测试使用 `/d/` 而 Git 返回 `D:/`，已规范化后重新通过。
- Windows Python：`tools/test-ci-reuse.py` 23 项通过；`reusable_followup` 针对 PR #184 真实提交 `938a2fde357bc690402df2bb437d742bfd9289eb` 与 `2c299f5f13b275402426bddfe717401a0d52463f` 返回 true。
- Windows Python：七宿主 `tools/test-agent-replay-config.py -v` 4 项通过；Skill 校验与 `git diff --check` 通过。宿主结果为配置命令回放，不等于真实交互测试。
- 仅放宽前一轮分类器变更；工作流和 CI 复用实现变化仍拒绝，缺失或跳过作业不能复用。真实 GitHub Actions 后续提交结果尚未验证。

## Change Log

## Follow-ups

## Version History

- v1 — planning.
