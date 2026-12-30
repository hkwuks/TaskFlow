# Plan — 简化任务版本变更记录
> Task version: v1
> Status: completed

No spec required — 修改现有版本转换及审批流程。

## Reference Pointers

- TaskFlowDocs/repository-docs/index.md、LICENSE：文档路由和适用许可。
- CONTRIBUTING.md、CODE_STYLE.md：插件改动在工作区分支实施，CI 负责完整矩阵，保持任务文档与 Shell 约定。
- hooks/version、hooks/version-inheritance、hooks/task：版本转换、批准和重入的既有入口。
- skills/taskflow/ 和双语 README：跨宿主共享的使用规则和说明。

## Related Tasks

- TF-20261111-257dbf：原任务防止设计和要求在升版时丢失，本次保留其目标并简化记录。

## Skills / Tools Used

- [PRD] Unaided — considered: requirements elicitation and framing；依据用户明确确认的方案归纳验收。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 先处理真实转换与审批，再同步说明。
- [Test] Declared `agent-skills:test-driven-development` — 先验证旧版本实际行为，再检验新流程。

## Capability Contributions

- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 将转换检查和说明验证按依赖顺序组织。
- [Test] `agent-skills:test-driven-development` | plan.md#Steps | 使用真实版本转换和批准入口覆盖新增行为与历史资料。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 2 | 验证宿主使用的共同技能与共享版本命令。
- host-coverage/codex: Step 2 | 验证宿主使用的共同技能与共享版本命令。
- host-coverage/codebuddy: Step 2 | 验证宿主使用的共同技能与共享版本命令。
- host-coverage/dsh: Step 2 | 验证宿主使用的共同技能与共享版本命令。
- host-coverage/trae: Step 2 | 验证宿主使用的共同技能与共享版本命令。
- host-coverage/gemini: Step 2 | 验证宿主使用的共同技能与共享版本命令。
- host-coverage/copilot: Step 2 | 验证宿主使用的共同技能与共享版本命令。

## Preconditions

- 用户已确认会话中的方案；工作区基于已核验的 main；Agent 会话不切换工作区。

## Plan Review

- Verdict: sound
- Coverage: Step 1 覆盖验收 1–2；Step 2 覆盖验收 3。
- Verifiability: 使用真实版本转换和批准入口检查成功与拒绝分支，覆盖重复升版和非 Git。
- Layer ownership: 修改插件自身行为、测试和说明，不重写历史任务，不以修改测试代替实际验收。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-29 21:30 +0800
- Approved version: v1
- Approved scope: PRD / Plan
- Approved repository checks: 846fdd0aa6764f9cd69956febb375328222a1039

## Steps

先以真实转换及批准入口建立回归，再更新实现，最后同步宿主说明并核验。

### Step 1 — 版本转换及批准检查

- Goal: 新版本变更只在 Plan 中记录，历史资料可恢复并保留批准边界。
- Dependencies: 用户确认方案。
- Files: hooks/version、hooks/version-inheritance、hooks/task 及相关测试。
- Implementation checklist:
  - [x] 先通过真实工作流测试新归档、缺失说明及连续升版。
  - [x] 调整版本转换和批准检查，保留旧资料、批准与 Git 基线。
- Acceptance: PRD 验收 1–2。
- Verification: 跑版本转换及审批的 Shell 夹具，包括非 Git 与旧归档。
- Rollback: 撤销本步骤插件与测试更改，不动已有历史归档。
- Status: done

### Step 2 — 说明与验证

- Goal: 用户及各宿主看到一致、可读的版本记录规则。
- Dependencies: Step 1。
- Files: skills/taskflow/、双语 README 及受影响测试。
- Implementation checklist:
  - [x] 更新共享技能、运行时文档、双语 README 和受影响断言。
  - [x] 验证共享实现和各宿主打包路径，记录真实检查与限制。
- Acceptance: PRD 验收 3；所有受影响宿主共享同一版本流程。
- Verification: 运行针对性 Shell 检查、打包路径检查和 git diff --check；完整矩阵由 CI 执行。
- Rollback: 撤回本步骤文档和测试改动。
- Status: done

## Checkpoints

- 先让真实版本转换与审批通过，再完成用户文档和共享宿主核验。

## Verification / Review

- 2026-12-30: PR code commit `5c810eb49802bb868e8d07f5c31bcf48ecb6d2da` passed the [Hooks workflow, attempt 4](https://github.com/hkwuks/TaskFlow/actions/runs/52553187949): Ubuntu, macOS, all Windows jobs, release, evals, CI reuse and Todo audit. macOS attempts 1-3 did not finish; attempt 4 ran successfully.
- PR template mapping: summary and scope describe readable version history; traceability is TF-20261229-64faf9 targeting hkwuks/TaskFlow main; verification includes the linked code CI, git diff --check and Skill validation; host coverage distinguishes static checks from unrun real sessions.

- PR Hooks run 52549262775 found a synthetic version-bump fixture bypassing the actual transition, and Windows Git failed to read a prior Plan from a long Unicode path. The fixture now performs real transitions; Git blob reads use cat-file. The revised PR CI is the final cross-platform check.

- PR 初次 Hooks 运行 52546506263：Ubuntu 和 Windows fixtures-b 因 Git 基线测试夹具缺少完整批准字段失败；已补全字段并验证拒绝原因，Windows 本机完整 test-version-baseline 通过。

- 发布前审查：核对升版、审批、恢复和 Copilot 副本；Git 历史改写后旧提交可能不可恢复的限制已保留。
- 使用已有 torch Python 环境并设置 PYTHONUTF8=1，Skill quick_validate 通过。

- 2026-12-29 Step 1: 最终回归通过，覆盖混合、索引移除及两种隐藏索引标记。

- 2026-12-29 Step 1: Added regression for documents removed from the Git index; rerunning verification.

- 2026-12-29 Step 2: 共享宿主映射、Copilot 一致性、Gemini 打包及针对性 smoke 已验证；未运行真实宿主会话。

- 2026-12-29 Step 1: Git, file-mode, mixed-mode and historical approval fixtures passed in root and Copilot copies.

- 根插件 hooks/test-version-inheritance：Git 恢复、空摘要拒绝、旧版本校验、历史格式、文件模式连续升版、混合模式、索引移除及隐藏索引标记通过。
- Copilot 独立副本的此前完整回归与最终隐藏索引专项通过；八份相关文件与最终根目录 SHA-256 一致。
- 单独执行历史版本恢复完整性及未提交文件保护 smoke 片段，均通过。
- tools/build-gemini win32 实际构建，版本脚本及技能文档哈希一致；未执行真实宿主会话。
- Bash 语法检查及 git diff --check 通过；完整跨平台 CI 矩阵未在本机运行。
- host-coverage/claude-code: verified | reference/host-coverage.md
- host-coverage/codex: verified | reference/host-coverage.md
- host-coverage/codebuddy: verified | reference/host-coverage.md
- host-coverage/dsh: verified | reference/host-coverage.md
- host-coverage/trae: verified | reference/host-coverage.md
- host-coverage/gemini: verified | reference/host-coverage.md
- host-coverage/copilot: verified | reference/host-coverage.md

## Change Log

- 2026-12-29 v1 — 按用户确认的方案简化版本记录。

## Follow-ups

- 无。

## Version History

- v1 — 实现和针对性检查完成，待验收。
