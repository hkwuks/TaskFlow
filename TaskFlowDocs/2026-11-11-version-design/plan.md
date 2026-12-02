# Plan — 升版时逐项核对有效设计
> Task version: v2
> Status: ready

## Spec Pointers

- `spec.md` 和 `prd.md` 的验收。

## Reference Pointers

- `TaskFlowDocs/repository-docs/index.md`、`CONTRIBUTING.md`、`CODE_STYLE.md`、`skills/taskflow/SKILL.md`。
- `hooks/version`、`hooks/task`、现有版本或工件参考和冒烟用例。

## Related Tasks

- 当前 Todo TF-20261111-257dbf。
- 仓库规则声明和完成证据见 PR #158，旧版机械保留见 old/v1。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 对照真实案例，确认当前工作流遗漏和替代方案。
- [Spec] Declared `agent-skills:spec-driven-development` — 明确该层输入、输出及错误语义。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 按依赖拆成三步及验收。
- [Test] Unaided — none applied; considered: testing strategy.

## Preconditions

- 用户已同意整体方向。当前计划待批准后才实施。
- 当前分支源于已核对的远端 main。如开始编码前 main 包含相关规则改动，先同步并按仓库规定核对五宿主要求。

## Plan Review

- Verdict: sound
- Coverage: 所有要求和验收分配给下方三个步骤和合成案例。
- Verifiability: 通过真实命令检查拒绝与成功路径，基于独立夹具和已知证据，验证前后读回产物。
- Layer ownership: 升版命令保存旧版清单，Plan 保存去向和可复核理由，批准命令只机械核对结构。Agent 与用户核实语义和范围。

## Approval

- Status: requested
- Approved by: pending
- Approved at: pending
- Approved version: pending
- Approved scope: pending

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 在该宿主用候选 TaskFlow 的版本和批准入口走一轮，记录可验证的提醒与状态。
- host-coverage/codex: Step 3 | 核对该宿主的已出厂入口能执行共同的版本和批准 CLI，记录模拟与实测的区分。
- host-coverage/codebuddy: Step 3 | 检查已接线的 TaskFlow 入口，在适用的隔离夹具核实共享版本检查。
- host-coverage/dsh: Step 3 | 检查 dsh 挂载的 TaskFlow skill 和命令，验证共同脚本可被通过其入口调用。
- host-coverage/trae: Step 3 | 核对 Trae 文档和 Windows 执行路径，验证共同脚本与手动路径。

## Steps

### Step 1 — 冻结旧事项并写清对照规则

- Goal: 升版时保留旧版要求、约束、验收和已完成计划步骤的可查来源。
- Dependencies: 用户批准 v2。
- Files: hooks/version、版本参考和独立测试夹具。
- Implementation checklist:
  - [ ] 在升版改变根正文之前，从旧版提取可定位事项和已完成步骤状态，保留来源版本、文档位置和对应凭据。
  - [ ] 允许主代理从旧正文补录关键的未结构化事项。给出保留、修改、延期、废止以及整体变向的记录格式。
- Acceptance: 相同旧版产生可稳定核对的清单，根正文与历史归档保持现行行为。
- Verification: 使用包含三个文档、一个已完成步骤和一条未结构化约束的隔离任务，比较升版前后产物。
- Rollback: 回退清单生成，保留已有归档和审批记录。
- Status: pending

### Step 2 — 在实际批准入口核查遗漏

- Goal: 让审批能定位漏掉、错误指向或未说明退出原因的前版事项。
- Dependencies: Step 1 提供绑定到旧版本的来源。
- Files: hooks/task、共用检查器及工件参考。
- Implementation checklist:
  - [ ] 核对覆盖、目标位置、延期条件和废止原因。旧版链接本身不能当作新版正文。
  - [ ] 对已完成条目区分沿用旧证据和使用新输入重跑。记录新的明确决策，由评审判断语义。
- Acceptance: 沙箱内真实 task approve 拒绝遗漏、旧链接替代和无理由废止；完整调整或有清楚范围的变向能批准。
- Verification: 比对失败前后的 Plan 审批字段、源快照以及成功批准的版本。
- Rollback: 回退升级审批的新增检查，保留普通批准行为。
- Status: pending

### Step 3 — 重放 GoGo 版本变更并核对宿主

- Goal: 用具体案例确认升版后只执行新 Plan 也能看到完整承诺。
- Dependencies: Step 2 的通过和拒绝入口。
- Files: 合成 GoGo 夹具、各宿主共享说明和验证证据。
- Implementation checklist:
  - [ ] 在用例中把组队提升为阶段一，同时保留独立首派、权限和失败修订，保留旧实验回执。
  - [ ] 逐宿主确认能调用同一个版本及批准检查入口，分开记录真实宿主和合成验证。
- Acceptance: 优先级可以改变，未交代的旧项会被发现。五宿主结果均有证据或限制说明。
- Verification: 定向回归、三系统冒烟和跨宿主记录。
- Rollback: 回退夹具和新规则说明，保留任务历史。
- Status: pending

## Checkpoints

## Verification / Review

- 已对照原仓库规则与实际 GoGo 案例的完成和待验证步骤。当前仅为待审设计。

## Change Log

- 2026-12-02：根据用户确认的两个修复方向维护原 Todo 并形成当前计划。

## Follow-ups

## Version History

- v2 — planning.
- v1 — archived under old/v1.
