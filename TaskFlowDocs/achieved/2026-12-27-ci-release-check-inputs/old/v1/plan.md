# Plan — 发版检查不复用旧结果
> Task version: v1
> Status: checking

## Related Tasks

- TF-20261227-95f7d7：本任务收紧该项中依赖 Git 文件树之外输入的发版检查。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 从脚本确认标签和历史是独立输入。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 删除复用路由，保留路径选择。
- [Test] Declared `agent-skills:test-driven-development` — 对照成功历史作业与实际 workflow 门控。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 找到不在文件树里的输入。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Remove release reuse | 界定保留与删除的路由。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 1 — Remove release reuse | 测成功旧作业不能替代当前检查。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/codex: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/codebuddy: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/dsh: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/trae: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/gemini: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/copilot: Step 1 | 保持宿主发版检查选中后运行。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 验证发版门控和复用输出。

## Plan Review

- Verdict: sound
- Coverage: 分类不变，发版检查不能复用。
- Verifiability: 可信历史作业成功也忽略，其他组仍按原边界。
- Layer ownership: workflow 负责执行，复用脚本只输出可复用组。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-27 22:46 +0800
- Approved version: v1
- Approved scope: PRD / Plan
- Approved repository checks: 4fce7f5d63537bcc35f04cce01ec1a32c45185e4

## Steps

### Step 1 — Remove release reuse

- Goal: 发版标签检查独立执行。
- Dependencies: 合并后的主分支规则。
- Files: workflow、复用脚本及其测试。
- Implementation checklist:
  - [x] 回归验证成功历史作业也不能复用。
  - [x] 删除发版检查的复用路径并执行本地 CI 校验。
- Acceptance: 选中的发版检查每次运行。
- Verification: 运行 `tools/test-ci-reuse.py` 并解析 workflow。
- Rollback: 回退本任务提交。
- Status: done

## Verification / Review

- 红灯：旧 workflow 存在 `reuse_release` 门控，可把选中的发版检查跳过。
- 绿灯：25 项复用测试、7 项本地 CI 凭据测试通过；解析 workflow 验证无复用门控且仍完整 fetch Git 历史，main 与发版路径分类仍选中检查；Todo 审计不受影响。
- 本轮未在 GitHub 跑三平台矩阵，也未推送或发布。

## Version History

- v1 — planning.
