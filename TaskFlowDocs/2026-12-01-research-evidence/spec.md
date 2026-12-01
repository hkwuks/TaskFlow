# Spec — 研究证据进入 PRD、Spec 和 Plan
> Task version: v1

## Objective and Success Criteria

任务通过稳定证据 ID 把出处、复核方法和每阶段实际影响串起来。批准检查只覆盖明示标记的任务，验收以 PRD A1–A4 为准。

## Architecture Boundaries and Responsibilities

任务内索引保存人能复核的证据。TaskFlow 检查声明、ID、结构和引用。Agent 或负责人核实证据真假、相关性和局限，负责决定能否支持结论。`Skills / Tools Used` 继续解释本阶段如何使用能力，`External Facts` 继续声明、核对文档所依赖的外部事实。

## Evidence Use

- E-01: 索引将来源支持的范围、可复核的位置和限制分列。宿主公开说明不会自动作为某个候选版本已执行的结果。
- E-02: 保存能定位到源码和提交的仓库证据，并允许直接通过读源码或复算复核。本机没有专用研究能力时仍有可核查输入。

## Interfaces, Data Flow, and Contracts

1. PRD 通过唯一的 `## Research Evidence` 和 `- Mode: required` 标记。模板保持未启用状态，遇到以研究作决定的 TaskFlow 任务由 Agent 建议添加。只在已标记时检查证据。
2. `reference/evidence.md` 用 `## E-XX` 标识一项已核实证据。字段为 `Source`、`Finding`、`Verify`、`Limitation`。来源是公共 URL 或明确的共享材料定位。Local command、计算方法、版本或章节写入复核位置。每个 ID 在任务内唯一。私人账户、内部密钥及未脱敏数据仅在原项目的私有位置保存。
3. PRD、Spec 和 Plan 以 `## Evidence Use` 下的 `- E-XX: <对当前文档具体影响>` 引用索引。未核实处可用按组排列的 `Unknown`、`Impact`、`Verify`。结构只确认可核查的表述，语义由评审读原材料。
4. 已标记任务每份实存核心文档至少有一条证据用途或一组完整未知。Spec 按现有约定免写时仍在 Plan 解释依据。只有实际引用了证据时索引才必须存在。
5. `hooks/research-evidence <task-dir>` 作为只读诊断入口，`hooks/task approve` 调用同一检查。失败给出文档名、字段或证据 ID，退出前不改变审批或任务状态。现有外部事实与能力台账验证继续执行。
6. 证据索引允许组合来源和方法。阶段可复用其他阶段的证据，引用写明当前决策。后续新证据可追加新 ID 并修改相应判断，是否需要重新批准按现有任务版本规则处理。

## Invariants and Compatibility

证据归属当前任务。不同任务或版本的材料需保持来源可追到原位置，并在本任务索引声明采用的具体范围。普通任务不额外要求证据文件。目录和 Markdown 示例中的结构不应被误判为生效声明。共享文档的链接和可复核方法不得指向只有撰写者可读的私有材料。

## Validation and Error Semantics

拒绝重复标记、悬空引用、重复 ID、不完整的一组未知和缺失索引字段。要复核证据所主张的内容时去其原始来源。证据结构通过后仍需核对研究问题与真实来源的一致性。

## Design Decisions and Alternatives

只增加一种可选标记、一个任务级索引、一个阶段用法小节。继续复用 TaskFlow 已有批准入口和 Markdown 限定字段，不增加第三方运行时或强制外部工具。

## Open Questions

无待解决的需求选择。
