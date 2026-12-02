# Spec — 升版时逐项核对有效设计
> Task version: v2

## Objective and Success Criteria

- 在保留现有历史归档和语义评审的基础上，让 TaskFlow 批准前能发现旧要求没有交代去向。

## Architecture Boundaries and Responsibilities

- 升版命令保存旧版清单，Plan 保存去向和可复核理由，批准命令只机械核对结构。Agent 与用户核实语义和范围。

## Project Structure / Affected Files

- hooks/version、hooks/task、版本与工件参考、专用回归。

## Interfaces, Data Flow, and Contracts

- 利用选定的旧快照生成本次升版的清单。已结构化的编号或标题按来源定位，未结构化但重要的事项在评审时补入。清单与版本绑定。新版引用需要能在该版本找到，单独链接到旧版不视为保留。完成步骤可在新计划以历史结果及证据体现。

## Invariants and Compatibility

- 使用当前工作树和任务版本；保留已批准历史。五宿主使用共用实现和相同证据语义。

## Validation and Error Semantics

- 缺少前版来源、去向、有效新位置或退出理由时，报告缺项并停止批准。已批准的首次任务、未升版任务不增继承义务。

## Code and Test Constraints

- 用现有扩展名为空的 Bash 工具和适用的 smoke 入口，保持失败时源材料与审批状态可查。真实宿主观察与夹具结果分开记录。

## Design Decisions and Alternatives

- 旧报道为 v1 证据，v2 将原本仅靠提示的要求改为结构化批准检查。保留批准决定权和人工语义判断。

## Open Questions

- 无未列的外部依赖。
