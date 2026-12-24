# Copilot replay and diagnostic integration
> Task version: v1
> Status: completed

## Goal

Build high-quality synthetic Copilot replay tests compatible with TaskFlow diagnostic logging.

## Task Kind

- Kind: capability

## Background / Confirmed Facts

## Requirements

- 在 Copilot 启动和工具完成事件复用现有诊断记录，保持默认关闭、白名单、异步和大小上限。
- 使用合成事件验证允许、拒绝、隐私与其他宿主不回归。
- 不将回放结果声称为真实 Copilot 宿主验证。

## Acceptance Criteria

- Copilot 事件接入诊断；关闭不写入，开启后只输出既有白名单字段且不泄露输入。
- 覆盖缺失阶段拒绝、已登记阶段放行和只读不拦截。
- 检查 Windows 和 Unix 命令配置并运行跨宿主夹具。

## External Facts

- Depends on external facts: yes
- Source: https://docs.github.com/en/copilot/reference/hooks-reference
- What it settled: PascalCase uses snake_case payloads and Edit/Write matcher mapping.

## In Scope

## Out of Scope

## Risks / Deferred Items

## Open Questions
