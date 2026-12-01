# Plan — 长期研究、父子任务与自动化派发
> Task version: v2
> Status: ready

## Spec Pointers

- `spec.md` 和 `prd.md` 的 A1–A5。

## Reference Pointers

- `old/v1/plan.md` 保存 PR #156 的实际交付与验收。
- 基线 `main@92b10c6`。任务分支 `feature/2026-12-01-recurring-tasks-v2`，工作树 `D:/WorkSpace/Agent/TaskFlow/.worktrees/2026-12-01-recurring-tasks-v2`。
- `hooks/test-recurring-tasks` 的现有夹具覆盖同一窗口补缺、竞争和接管。用例需增加完整漏跑周、同期月度任务及宿主实际唤醒。

## Related Tasks

- Related: `TaskFlowDocs/achieved/2026-10-08-task-open-and-continuation/` 的父子需求协调规则。
- Related: TF-20261201-d3ab22。研究文档证据使用独立登记，可并行调查。

## Related Todos

- Primary Todo accepted: no
- TF-20261008-ca2fce 为主 Todo。v1 已验收，v2 各阶段和整体验收尚待执行。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — purpose: 将原始要求和 v1 遗漏写成可验收需求。outcome: 确定从开题到结束的边界。incorporated: PRD A1–A5。
- [Spec] Declared `agent-skills:spec-driven-development` — purpose: 明确计算、派发和记录的接口。outcome: 确定输入、失败语义与兼容边界。incorporated: Spec 的六项接口约定。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 细分可独立验证的实现。outcome: 建立前置关系和分阶段检查点。incorporated: Steps 1–8。

## Plan Review

- Verdict: ready for user review。v1 的记录和锁继续复用，先把漏跑与补数做成可独立验证的手动闭环。
- Coverage: A1 由 Steps 1–3 覆盖。A2 由 Steps 4–5 覆盖。A3 由 Steps 3、5、6、8 覆盖。A4 由 Steps 2、7、8 覆盖。A5 由 Step 8 覆盖。
- Implementation gate: 本次只形成待审方案。A5 的测试日程需要有实际运行授权和可用的宿主。

## Approval

- Status: requested
- Approved by: pending
- Approved at: pending
- Approved version: pending
- Approved scope: pending

## Steps

### Step 1 — 在批准的 Plan 记录执行规则

目标文件：`references/recurring.md`、规则读取器、相关夹具。前置：无。

- [ ] 定义选择研究、日历、频率、开始与结束、工作树和执行入口所需的最小字段。给出一份周度和一份月度研究样例。
- [ ] 只读解析规则，并在字段重复、无效或越界时指出应修的位置。
- 验收：两个样例解析唯一。普通任务和既有无规则任务保持可读，错误输入无任何写入。
- Status: pending

### Step 2 — 查询到期、遗漏和待补窗口

目标文件：规则读取器、到期查询、窗口测试。前置：Step 1。

- [ ] 为固定检查时刻生成到期窗口，对照已有记录依次输出旧缺口、未运行旧窗、新到期窗。
- [ ] 处理周月分割、跨年、闰日、时区、节假日已核实以及期首期末裁剪。
- [ ] 依据新版 Plan 判定可沿用、待复核和需重算的历史检查点。
- 验收：给定固定时刻，整周漏跑、前一周少一天和本周已齐同时可见。测试窗口精确到日期，未来窗口不出现。升版后明确沿用的窗口不会进入待跑列表。
- Status: pending

### Step 3 — 手动一次续跑多个窗口

目标文件：`task-run`、使用说明、`test-recurring-tasks`。前置：Step 2。

- [ ] 由任务和检查时刻得到本轮待处理项，逐窗复用领取、保存和恢复。定义遇忙与缺数时下一窗口如何继续。
- [ ] 用窗口标识复跑采集与检查点。每轮完成交接并释放本会话成员。
- 验收：一次手动续跑有一窗忙、一窗待补、一窗完整。完整窗只保存一次，忙窗保留原领取，其他工作树成员状态正确。
- 检查点：A1 手动闭环与 v1 冒烟均通过后进入父子和宿主接入阶段。
- Status: pending

### Step 4 — 父任务看见到期、缺口和期末证据

目标文件：`task-children`、到期查询、测试夹具。前置：Step 2。

- [ ] 汇总周度、月度子研究的最新结果、逾期窗口、待补项和可供期末验收的证据。
- [ ] 对子任务不可用、出现多副本、过期父依据和旧版本结果分别给出原因与下一步。
- 验收：一期周观察遗漏，月度对照已经产出。父任务同时读出两者。整次读操作没有修改文件或工作树占用。
- Status: pending

### Step 5 — 父任务升版先复核再领取

目标文件：`task-run`、`task-children`、父版本测试。前置：Step 4。

- [ ] 复用父路径和版本校验，在领取和结果发布前核对父依据。人工复核结论写在子任务 Plan。
- [ ] 区分仅更新依据与影响子任务已批准契约。后一种先走子任务版本和批准流程。
- 验收：父 v2、子依据 v1 时派发受阻。子补记 v2 后可继续。父版本在领取与保存之间变化时旧结果不发布。单独研究不受父规则约束。
- 检查点：父负责人能按同一口径看到两项任务及阻塞原因。父依据错误时无法绕过写入检查。
- Status: pending

### Step 6 — 把到期工作交给已绑定的执行者

目标文件：`task-dispatch`、规则及使用说明、派发测试。前置：Steps 3、5。

- [ ] 只读列出所选 Todo 或父任务显式子任务范围内的到期资格、绑定和拒绝原因。未知或歧义目标有恢复提示。
- [ ] 宿主唤醒和手动续做共用窗口协议。绑定错、版本过时、工作树不符、无明确执行者时可诊断。同一已批准窗口始终使用同一标识。
- 验收：定点唤醒正确识别应执行的周/月子任务；对阻塞子任务给原因。手动、宿主同时领取只保存一份检查点。旧执行者迟到不能覆盖。
- Status: pending

### Step 7 — 到期收尾和验收交接

目标文件：到期查询、汇总、`references/recurring.md`、终止测试。前置：Steps 4、6。

- [ ] 区分普通完成轮、待处理缺口、子任务期末证据和父任务验收。截止后只保留可补的已存在窗口。
- [ ] 写清完成或取消后的宿主日程处置，记录实际回执、失败原因或待处理状态。
- 验收：三个月期末到达时不新开下一轮。仍缺数据则显示待补，负责人可以基于证据作决定。归档后迟到触发有明确返回结果。
- Status: pending

### Step 8 — 真实 Codex 唤醒端到端验收

目标文件：验收记录、测试夹具、宿主接入说明。前置：Steps 6、7，测试日程授权。

- [ ] 用合成周度、月度数据，故意漏跑一周，并保留旧缺口和已到齐新数据。同一次手动与真实 Codex 唤醒触发冲突。另测父升版和已归档后迟到触发。
- [ ] 从宿主实际唤醒查到 Todo、窗口、执行结果、工作树成员释放与父任务读回。期末后记录宿主实际暂停或终止状态。
- 验收：A1–A5 都有可核对的输出。三平台 CI 证明脚本行为，真实 Codex 轨迹证明宿主集成和真实日程的关闭状态。
- Status: pending

## Verification / Review

- 规划核对：v1 的阶段与原始验收保存在 `old/v1/`。本次尚无 v2 实现测试结果。
- 回退边界：每两至三个步骤形成可独立复核的提交。v2 的配置暂未启用时沿用原指定窗口入口。保留已有研究结果与领取账本。

## Change Log

- 2026-12-01 v2 — 沿用原主 Todo。增加研究规则、到期计算、父版本写入校验、宿主派发、期末验收和真实宿主验证。研究文档证据登记为独立 Todo。
