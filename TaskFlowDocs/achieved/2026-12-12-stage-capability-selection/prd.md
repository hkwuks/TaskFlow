# 修复阶段工具选择和贡献引用

> Task version: v1
> Status: completed

## Goal

让 PRD、Spec、Plan 和 Test 在起草前先检查可用能力，并让 Agent 在申请批准前验证工具贡献定位。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- Skill 管理项目的两份 v2 计划先以 Unaided 登记。当时有适用的任务拆解技能。
- 现有 Unaided 入口只验证概念类别，单写 work breakdown 也能释放 Plan。类别只描述工作内容，无法说明 Agent 检查过哪些候选。
- 后续真实使用的能力已登记，但贡献行写成了带 Declared 的自由格式。审批拒绝了该行，补齐规范格式和实际章节后才通过。
- 本地校验复现了错误格式、无效章节和有效贡献三种结果。

## Requirements

1. PRD、Spec、Plan 和 Test 按同一套规则检查实际候选。有适用的能力就调用，由宿主观察或由 Agent 显式登记真实使用。
2. Unaided 必须说明查了哪里。查到候选时逐项记下名称和与当前任务有关的不适用原因。无候选时明确记录结果。
3. 在请求批准之前显示贡献行格式，并允许读取已写好的产物做验证。校验须核对该阶段的选用记录和当前版本实际存在的产物章节。
4. Claude Code、Codex、CodeBuddy、dsh 和 Trae 走共用路径。项目可以继续使用自己选定的能力，未安装助手能力的用户仍可完成任务。

## Acceptance Criteria

- 仅提供阶段概念的命令无法释放任何一个阶段，四阶段均有回归用例。
- 适用能力实际使用后可继续。确实无候选或候选均不适用时，有具体核对记录的 Unaided 可继续。
- 未更正当前选用记录时，不能用 Unaided 绕过已选能力。不同阶段或任务的证据不会被误用。
- 错误贡献行、错能力、无效章节在申请批准前即可发现。有效贡献通过提前检查和审批的同一个规则。
- 现有批准与归档不被回写。复现原失败时使用脱敏用例。

## External Facts
- Depends on external facts: no
- Why not: 判断来自 `hooks/task` 和 `hooks/capability-contribution` 的记录及校验，本地聊天用于复现。

## In Scope

共享的阶段选择、Unaided 核对、贡献检查、五宿主入口指导、针对性回归。

## Out of Scope

历史文档修改、用户插件配置、指定某个供应商或工具、发布。

## Risks / Deferred Items

CLI 可验证核对记录的结构和绑定关系。候选是否真适用、工具对产物是否有实质帮助由 Agent 比较和审阅。

## Open Questions

无。
