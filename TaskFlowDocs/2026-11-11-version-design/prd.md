# 升版时逐项核对有效设计
> Task version: v2
> Status: in_progress

## Goal

在保留现有历史归档和语义评审的基础上，让 TaskFlow 批准前能发现旧要求没有交代去向。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- v1 已验证升版脚本会保留根正文和归档。其对照评审是非阻断指导。GoGo 的增量 v4 在编辑时漏带已批准条目，后来才补回。
- 旧报道为 v1 证据，v2 将原本仅靠提示的要求改为结构化批准检查。保留批准决定权和人工语义判断。

## Requirements

- 冻结前版的核心事项，至少覆盖可定位的需求及验收、设计约束和计划步骤，包含完成状态与证据。由主代理补入关键但未结构化的要求。
- 在新版逐项记录保留、修改、延期或废止。保留或修改须能定位新版正文；延期须给出阶段或触发条件。整体换方向可以说明范围与理由。
- 批准前检查完整性、指向和解释。语义等价和取舍仍由 Agent 与用户评审。已完成工作带着既有证据继续有效，以新输入重跑时保留历史结果和新结果的区别。

## Acceptance Criteria

- 真实升版中，新增第一阶段并移动旧步骤，逐项交代后可批准。只留下旧版链接、漏掉旧约束或删掉原完成记录，均被拒绝且保持原审批状态。
- 真正更换方向时，以明确的理由和范围处理旧项，能走同一批准流程。普通首次规划和未升级的任务继续使用现有路径。
- 共用 CLI 和规划说明覆盖 Claude Code、Codex、CodeBuddy、dsh 和 Trae。宿主可用性和实测范围分别记录。

## External Facts

- Depends on external facts: no
- Why not: 本次实现的规则、既有阶段、版本快照和检查入口位于 `skills/taskflow/SKILL.md`、`hooks/task` 和 `hooks/version`。案例以合成夹具验证。

## In Scope

- TaskFlow 的源快照、对照格式、批准校验和五宿主共享说明。保留 v1 的历史版本和人工语义核对。

## Out of Scope

- 回填历史任务、自动判定自然语言等价、重写 DecisionTuning 的活跃计划。

## Risks / Deferred Items

- 自然语言质量和取舍由评审核实。确定性校验检查可定位的结构和条件。

## Open Questions

- 通过待审计划确认具体实施边界。
