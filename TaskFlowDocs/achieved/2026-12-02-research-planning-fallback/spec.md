# Spec — 让研究和决策计划在无专用工具时也可执行
> Task version: v1

## Objective and Success Criteria

- 对已纳入 TaskFlow 的研究、方案决策和实验任务提供同一质量要求。工具合适时记录其实际贡献，无合适工具时可按内置流程产出完整计划。

## Architecture Boundaries and Responsibilities

- TaskFlow 提供选择条件、无工具方法和结构审查。工具或模型提出方案和方法。原资料、决策和工作区由当前任务维护。

## Project Structure / Affected Files

- 项目内 TaskFlow 技能和工件参考、现有阶段与批准入口、研究型计划样例和回归。

## Interfaces, Data Flow, and Contracts

- 为已经进入 TaskFlow 的研究、方案决策和实验提议使用相应计划类型。开放问题阶段可以调用任一合适的发散能力。有或没有工具均用相同 Plan 产物。沿用 Unaided 记录形状。按计划类型核对证据/未知、可执行方法、逐步交付与验收，实验要求额外的可比较与复跑条件。

## Invariants and Compatibility

- 使用当前工作树和任务版本；保留已批准历史。五宿主使用共用实现和相同证据语义。

## Validation and Error Semantics

- 核心产物空缺或验收不可执行时指出缺项。未知可写在计划中，须指出影响、优先获取什么证据以及哪些决定暂缓。

## Code and Test Constraints

- 用现有扩展名为空的 Bash 工具和适用的 smoke 入口，保持失败时源材料与审批状态可查。真实宿主观察与夹具结果分开记录。

## Design Decisions and Alternatives

- 原待办要求承认模型自身能力是兜底。保持现有 Unaided 登记，并用研究计划实际产物检验兜底是否有效。

## Open Questions

- 无未列的外部依赖。
