# 修复仓库规则提醒和验收漏检
> Task version: v1
> Status: completed

## Goal

让 TaskFlow 在开工和评审时都提示贡献规范，并对仓库明示的必查项，逐项检查计划和完成证据。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- 本机安装版和仓库的路由与批准脚本一致。隔离复现中，阶段不明和 review 都省略 CONTRIBUTING.md，design 列出了路径。
- 同一隔离仓库要求五个宿主。只写一个宿主、其余评审字段齐的计划得到 approve OK。PR #157 的批准计划也是只核对 PRD 的 A1–A5。
- 用户确认补齐贡献规范提示，由仓库声明必查项，批准查计划，完成查证据。

## Requirements

- 没有计划、阶段不明或进入 review 时，已有 CONTRIBUTING.md 应进入短提醒或相应路由。不把其他阶段的规则全部注入。长会话与手动入口都能找到来源。
- 仓库可在自己已有的贡献规范中声明一项需要逐项满足的检查和目标。批准计划时，对声明的每项给出适用性。适用项必须完整指向真实计划步骤和验证办法。
- 完成与直接归档共用同一个规则检查。已批准的要求要有可定位、内容非空的实际结果。无法接入的目标应记录具体宿主限制、来源和可用替代入口，待验证仍不能作为通过。
- 仓库未声明结构化检查时，仍按既有流程遵守并引用普通规则。本任务的通用引擎不解释任意政策正文。

## Acceptance Criteria

- 无计划启动、明确 review 和长会话评审提醒都能指到 CONTRIBUTING.md。不存在该文件和无适用 TaskFlow 任务时不制造规则。覆盖含空格路径及 Windows、macOS、Linux。
- TaskFlow 声明五个已有宿主。带 sound verdict 的单宿主计划若遗漏其他必需目标，真实 task approve 必须拒绝且原计划不变。
- 完整验证计划及有具体理由的不适用项可批准。完成时，缺失某目标证据或变更已批准的规则要求均拒绝。有效证据允许真实完成与归档。
- 逐项核对 Claude Code、Codex、CodeBuddy、dsh 和 Trae。使用已有适配和合成事件矩阵，确实能启动的宿主再隔离实测。运行时文档分别记录已接线、已实测和无法验证的内容。

## External Facts

- Depends on external facts: no
- Why not: 规则来源、阶段路由、共用关闭检查及现有宿主接线均在 `CONTRIBUTING.md`、`hooks/repository-docs-context`、`hooks/task`、`hooks/completion-gate` 和 `skills/taskflow/references/runtime.md`。隔离复现是本仓库行为。

## In Scope

- TaskFlow 仓库规则路由、声明、批准与完成路径，以及 TaskFlow 自己的五宿主规则。

## Out of Scope

- 本次修复范围为规则流程本身。PR #157 的独立原生调度接入、正式发布和已归档任务的迁移单独处理。

## Risks / Deferred Items

- 结构化校验能保证列出的目标和证据结构齐全。证据质量、任务适用性和宿主能力的判断仍由具名评审核实。

## Open Questions

- 三项设计取舍已由用户确认。
