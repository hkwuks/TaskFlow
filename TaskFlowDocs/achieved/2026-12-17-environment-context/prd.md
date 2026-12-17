# 环境快照注入
> Task version: v1
> Status: completed

## Goal

减少模型为了解日期、时间、系统和工作路径而重复调用工具，让会话获得有采集时间的环境快照。

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- 用户同意覆盖现有宿主；启动、恢复、压缩时注入，跨天或路径变化后刷新；时间是快照而非实时保证。
- 现有 SessionStart 和 UserPromptSubmit 已接入五种宿主；后者目前无状态。各宿主实际能力与验证程度不同。

## Requirements

- 提供本地日期、采集时间和时区、系统类型、会话工作目录及可辨识的项目根目录；明确各路径含义和未知值。
- 会话启动、恢复及压缩时刷新；同一会话跨本地日或工作目录变化时，下一次可观察的输入刷新，其余输入不重复注入。
- 精确时间或路径已可能变化时须即时核验；快照不授权项目外写入，也不覆盖用户规则。
- 覆盖 Claude Code、Codex、CodeBuddy、dsh 和 Trae；不能可靠支持的宿主明确限制及退化方式，不宣称已验证。
- 状态不可用、会话身份缺失、并发或钩子失败时安全退化，不阻断用户请求，不将未确认投递视作成功。

## Acceptance Criteria

- 测试启动、同日重复、跨日、路径变化、恢复和压缩；验证独立会话互不抑制。
- Windows Git Bash 的系统和路径不误标为 Linux；包含空格或非 ASCII 的路径可正确编码。
- 测试缺失身份、只读存储、并发与无效输入；不泄漏敏感信息或写入源码、任务核心文档。
- 各宿主事件格式和上下文注入有自动验证，并记录实际宿主端到端验证及未验证限制。

## External Facts

- Depends on external facts: yes
- Source: https://developers.openai.com/docs/hooks
- What it settled: Codex 钩子输入有会话 ID 和会话工作目录；实际事件与信任状态仍需现场验证。
- Source: https://developers.openai.com/plugins/build/plugins
- What it settled: 插件钩子需要用户信任且脚本必须存在于执行环境，安装不等于运行。

## In Scope

- TaskFlow 插件自身的钩子、必要的状态管理、宿主适配、测试和用户文档。

## Out of Scope

- 修改用户的 AGENTS.md、宿主全局配置或其他项目；保证模型一定遵循提示；实时追踪命令内部的临时工作目录。

## Risks / Deferred Items

- 上下文压缩、宿主自身事件支持、会话重用及状态持久性各不相同；必须区分模拟和实测。
- 状态可能记录路径和会话标识，存放位置、权限和清理策略需在实施计划中具体化。

## Open Questions

- 无未决的产品范围问题；具体宿主限制在验证后如实记录。
