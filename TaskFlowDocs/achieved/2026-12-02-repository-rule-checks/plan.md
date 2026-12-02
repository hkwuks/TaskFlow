# Plan — 修复仓库规则提醒和验收漏检
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md` 和 `prd.md` 的四条验收。

## Reference Pointers

- `TaskFlowDocs/repository-docs/index.md` 指向 `CONTRIBUTING.md`。贡献规范要求五宿主逐项覆盖，真实宿主验证与系统冒烟分别记录。`CODE_STYLE.md` 约束 Bash 检查和失败语义。
- `hooks/repository-docs-context`、`hooks/session-start`、`hooks/prompt-reminder`、`hooks/task`、`hooks/completion-gate`。

## Related Tasks

- TF-20260911-01 提供索引路由，TF-20261022-47c217 提供计划评审结构。本任务补的是规则从路由贯穿到完成的检查。
- PR #157 是缺口案例，其他宿主原生定时接入另由该任务负责。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 隔离复现路由状态和绕过批准，区分遗漏与宿主事件未送达。
- [Spec] Declared `agent-skills:spec-driven-development` — 设计仓库声明、批准约束和实际证据的同一契约。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 按规则发现、批准、完成三个可验证入口安排。
- [Test] Unaided — none applied; considered: testing strategy.

## Preconditions

- 用户批准 v1 后开始实现。开发工作树已从核对过的 main 基线创建。

## Plan Review

- Verdict: sound
- Coverage: 路由与提示由 Step 1 验收，单宿主计划的拒绝由 Step 2 验收，真实证据和关闭事务由 Step 3 验收。全宿主结果分别记录在 Step 1 与 Step 3。
- Verifiability: 以仓库声明作为独立期望。使用真实批准和完成命令，失败时比对原文件字节和归档不存在。宿主事件夹具与真实会话回执分别展示。
- Layer ownership: 路由负责提醒，仓库负责声明，计划和用户负责适用性，共用门负责机械核验。关闭前报告实际结果。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-02 10:00 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: d3351ca6f0bb41c51bbe6adbd2d09383c729e153

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 检查该宿主接线并用可运行的候选 hook 验证开工与评审提醒。
- host-coverage/codex: Step 1 | 校验实际插件接线和 Codex 事件封装中的规则路径提示。
- host-coverage/codebuddy: Step 1 | 核对已发布的 matcher 及事件回复形态，保存合成事件验证。
- host-coverage/dsh: Step 1 | 核对桥接事件的名称及输出形态，保存合成事件验证。
- host-coverage/trae: Step 1 | 验证无 cwd 的事件以当前工作树为准，并保存合成事件结果。

## Steps

### Step 1 — 提示早期与评审适用规则

- Goal: 同一 checkout 的贡献规范在阶段不明、明确 review 和长会话 reviewing 时可见。
- Dependencies: 用户批准 v1。
- Files: repository-docs-context、prompt-reminder、索引、相关冒烟和运行时说明。
- Implementation checklist:
  - [x] 阶段不明时仅补充贡献规范。review 加入贡献规范。修正相关任务路径处理。
  - [x] 复用既有每轮提醒，在新任务入口或评审提示中引用当前 checkout 的规则。为无法触发 hook 的宿主保留显式入口。
- Acceptance: 无计划、评审及含空格 checkout 通过回归，其他专属阶段及缺失文件处理保持准确。五宿主接线分别核对。
- Verification: 定向 Bash 回归，覆盖 SessionStart 和五个已接入的提醒封装。当前可用宿主隔离验证其实际事件。
- Rollback: 回退新增的提示与 review 路由。
- Status: done

### Step 2 — 在批准前逐项检查声明

- Goal: 即使评审字段齐全，漏掉已声明的一个适用目标也不能批准。
- Dependencies: Step 1 的路由可给出规则来源。
- Files: CONTRIBUTING.md、共享检查器、task 批准路径、项目内技能说明和功能回归。
- Implementation checklist:
  - [x] 声明 TaskFlow 的 Claude Code、Codex、CodeBuddy、dsh、Trae 五项目标。
  - [x] 对适用性、目标列表、现有 Step、验证办法和审批摘要进行校验。记录可复核的不适用理由。
  - [x] 回归规范中示例与实际声明的区分、普通仓库和单宿主失败用例。
- Acceptance: 真实 task approve 拒绝只写 Codex 的适用计划并保留原文件。五项齐全或有审查理由的不适用方案可批准。
- Verification: 正式 CLI、同一测试规则源和审批文件比对。
- Rollback: 同时回退 TaskFlow 声明与批准接线。
- Status: done

### Step 3 — 完成和归档逐项核查实际证据

- Goal: 未验证的规则以及已批准要求被删改时，完整关闭流程必须拒绝。
- Dependencies: Step 2 写入批准快照。
- Files: completion-gate、共享检查器、任务文档模板、运行时说明及回归。
- Implementation checklist:
  - [x] 检查已批准约束与实际证据，包括路径越界、空证据和同名歧义。
  - [x] 以真实 task complete 与 archive 复现失效和正常关闭。核对五宿主可用性和实际验证记录。
- Acceptance: 缺证据、已批准要求漂移、无效证据状态或不合法引用导致关闭被拒。满足所有适用义务时正常完成。
- Verification: 定向功能夹具、既有冒烟及发布/宿主入口相关检查，分别记录实际宿主和合成事件覆盖。
- Rollback: 回退完成门与对应验证规则，不改变已归档任务。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-02 Step 3: Windows full smoke, standalone Unicode launcher regression, completion and direct archive refusal and successful archive passed.

- 2026-12-02：Windows 全量冒烟退出 0，开放 stdin 子进程 106 秒结束。新增回归还通过 Windows run-hook.cmd 在中文及空格路径下的独立运行，并纳入 Windows 和 Bash 冒烟入口。

- 2026-12-02 Step 3: Focused completion and direct archive tests passed. Full Windows smoke still running.

- 2026-12-02 Step 2: The real approve command refuses a plan missing declared targets and approves a complete plan with a rule snapshot.

- 2026-12-02 Step 1: Windows Git Bash: startup and review routes on a checkout with spaces. Five host launcher configurations and synthetic UserPromptSubmit receipts checked.

- 2026-12-02：新增定向回归通过。批准前只列一个宿主会被拒；完整五项目标得到批准；完成和直接归档拒绝缺证据、越界证据、fenced 示例及批准后漂移，并验证成功归档。拒绝的关闭不改原 Plan、PRD 和 Todo。
- 2026-12-02：`hooks/release-check .`、Bash 语法和 `git diff --check` 均通过。
- [五宿主启动器和证据边界](reference/host-rule-checks.md) 为同一隔离夹具的受支持配置结果。记录真实宿主能否运行的独立状态。

- host-coverage/claude-code: verified | reference/host-rule-checks.md
- host-coverage/codex: verified | reference/host-rule-checks.md
- host-coverage/codebuddy: verified | reference/host-rule-checks.md
- host-coverage/dsh: verified | reference/host-rule-checks.md
- host-coverage/trae: verified | reference/host-rule-checks.md

- 2026-12-02：Windows Git Bash 隔离仓库显示当前 design 路由有 CONTRIBUTING.md，未建计划与 review 没有；违背五宿主规则的单宿主 Plan 获得 approve OK。
- 已核对当前插件关键脚本和仓库版本 SHA 一致。现有脚本结果不能证明当时具体会话收到提醒。

## Pull request

- 模板：.github/pull_request_template.md。英文标题与 Summary 说明规则提醒、计划批准、完成和直接归档的变更。
- Traceability：TF-20261202-34dd60 v1，范围为声明校验、共用宿主接线、回归与规则文档。目标 hkwuks/TaskFlow，远端 main 与分支基线均为 92b10c6，已用 git ls-remote 核对。
- Verification：本地 Windows 冒烟、定向夹具、五宿主合成事件、Bash 语法、差异和插件检查。[GitHub Hooks](https://github.com/hkwuks/TaskFlow/actions/runs/46796922376) 在代码提交 a01fb15 上通过 Ubuntu、macOS 和 Windows。
- Review boundaries：提交仅含本任务改动。未包含凭据或外部原始请求。Codex 和 Claude Code 的认证问题及其余宿主的实测边界保存在 reference/host-rule-checks.md。等待任务验收，先提交 Draft。

- 首轮 GitHub Hooks 中 Ubuntu 和 macOS 的新增规则回归均通过。旧回滚夹具漏复制 repository-rule-checks，未能进入预期的归档失败路径。补齐夹具依赖后，用独立 Bash 运行确认归档错误及状态回滚断言通过。

- 第二轮 Ubuntu 和 macOS 通过回滚用例，发现 hooks/README.md 和 runtime.md 的清单尚未收录两个新脚本。两处清单已补齐。

- 2026-12-02：用户确认合并 PR #158，按 TaskFlow 验收并归档。main 合入 #157 后（f671110），合并冲突仅在 Windows 夹具列表，已保留定时研究和仓库规则两组回归。Todo 保留了新 main 的原有条目及位置。本分支规则实现沿用已通过三平台测试的代码，合并提交将重新触发 CI。

## Change Log

- 2026-12-02：用户确认三项设计，登记独立缺陷任务。

## Follow-ups

## Version History

- v1 — planning.
