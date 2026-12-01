# Plan — 研究证据进入 PRD、Spec 和 Plan
> Task version: v1
> Status: planning

## Spec Pointers

- `spec.md` 的标记、证据和未知契约。验收以 `prd.md` A1–A4 为准。

## Reference Pointers

- `reference/evidence.md`。两类实际证据与可重复复核方法。
- 基线 `main@92b10c6`。工作树 `D:/WorkSpace/Agent/TaskFlow/.worktrees/2026-12-01-research-evidence`。分支 `feature/2026-12-01-research-evidence`。

## Related Tasks

- Related: `TaskFlowDocs/achieved/2026-10-31-external-facts/` 和 `TaskFlowDocs/achieved/2026-11-12-capability-outcomes/`。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — purpose: 把研究文档过薄拆成证据发现、呈现和审批三个可验收问题。outcome: 确定启用范围和未知处理。incorporated: PRD A1–A4。
- [Spec] Declared `agent-skills:spec-driven-development` — purpose: 定义证据编号、复核与审批边界。outcome: 明确中央索引和各阶段用途。incorporated: Spec 数据契约。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 将工作分拆为可验证的流程和门。outcome: 先跑文档样例，再接批准并复测。incorporated: Steps 1–4。
- [Test] Unaided — no capability applied to this phase; considered: testing strategy

## Evidence Use

- E-01: 用公开来源验证 PRD、Spec、Plan 三种引用会分别检查什么。样例公开说明只支撑能力边界，真实执行另验。
- E-02: 用源码和可重复命令验证本地分析同样能够推动需求、设计和测试。即使没有专用工具，文档仍要写出可以复核的选择。

## Preconditions

- 研究标记范围、索引集中记录、允许保留未知由用户确认。
- Plan 获批后开始实现。测试数据和样例使用公开或可共享材料。

## Plan Review

- Verdict: sound
- Coverage: Step 1 覆盖 A1、A2 的文档结构。Steps 2–3 覆盖 A1、A3、A4。Step 4 按真实样本复核 A2、A4。
- Verifiability: 样例可以从公共源或仓库基线独立复核。机械测试对照退出码、具体诊断和批准状态。内容评审核对来源实际改变的决策。
- Layer ownership: 索引持有可读证据，阶段工件持有基于这些证据的决定。结构检查保护执行入口，批准者判断充分性。

## Approval

- Status: requested
- Approved by: pending
- Approved at: pending
- Approved version: pending
- Approved scope: pending

## Steps

### Step 1 — 用两类证据走通三份文档

- [ ] 更新 Skill 和工件规则，说明建议标记、集中索引、阶段用途以及未知写法。
- [ ] 用 `reference/evidence.md` 的公开资料和本地分析构成可复核的样例，核对三份文件对同一证据写了不同的决定。
- Acceptance: 两个真实样例的来源、结论、限制和复核命令明确。一份研究结果的完整正文只存一处。
- Verification: 比对官方来源段落、Git 基线源码和三份规划文档的引用。检查没有专用 Skill 时的完整路线。
- Status: pending

### Step 2 — 检查证据索引与阶段引用

- [ ] 增加独立只读校验，解析任务标记、索引 ID、字段、阶段用途和未知组合。围栏中的示例不生效。
- [ ] 给出指向文件和字段的错误。为公共 URL、仓库材料、重复 ID、悬空引用、完整未知和免写 Spec 建立针对性 fixture。
- Acceptance: 完整证据和完整未知通过。不完整证据或无用法说明能准确拒绝。输入不引发文档写入。
- Verification: 运行新 fixture，使用正负用例核对具体错误与退出码。
- Status: pending

### Step 3 — 接入 TaskFlow 审批

- [ ] opt-in 任务复用同一校验结果。普通任务的审批与外部证据规则保持现有行为。
- [ ] 批准前捕获缺项，检查失败时保留原状态。追加验证工作流使用的脚本清单。
- Acceptance: 已标记的两阶段对照批准按预期通过或拒绝。既有无标记任务无额外门槛。
- Verification: 用真实 `task approve` 入口验证审批成功、缺证据时状态保持与 Spec 免写。
- Status: pending

### Step 4 — 复核两类真实样例和运行差异

- [ ] 对照公开来源和仓库内分析，解释证据分别改变需求、设计、执行和验收的哪个决定。
- [ ] 核对工具观察、来源记录和阶段用途可分别阅读，检查共享证据定位无隐私内容。
- Acceptance: 两个样例均由读者复核得到同样的结论边界。保留未知时有可执行的验证步骤。
- Verification: 记录真实样例审阅结果、结构校验、聚焦回归和三平台 CI。
- Status: pending

## Verification / Review

- 规划样例已读取公开来源和 Git 基线。当本 PRD、Spec、Plan 进入审批后，再实现检查器并用正反用例复核。
- 回退顺序：先撤批准入口，再撤校验器与模板。用户已有证据笔记继续可读。

## Change Log

- 2026-12-01 v1 — 用户确认三项需求边界，编写研究证据落地方案。
