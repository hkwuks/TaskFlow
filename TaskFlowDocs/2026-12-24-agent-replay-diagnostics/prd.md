# Build two-layer fixture replay and diagnostic logging coverage for all supported
> Task version: v1
> Status: planning

## Goal

Build two-layer fixture replay and diagnostic logging coverage for all supported agents

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- 现有 Copilot 测试以合成事件直接调用 Hook；不能证明真实宿主发现或触发 Hook。
- 现有诊断默认关闭、异步写入白名单；多数宿主已有配置，Gemini 配置没有诊断接线，其事件名称也不匹配当前解析器。

## Requirements

- 七个既有宿主均提供各自协议对应的确定性事件夹具，覆盖会话、工具、允许和拒绝及不适用边界；适配各宿主实际能力，不能通过虚构事件冒充支持。
- 诊断独立于测试：宿主可观察事件进入现有诊断模块，默认关闭、不阻塞、不记录原始输入输出、命令、凭据或路径；保留已有日志格式与导出。
- 优先使用可公开、已授权并脱敏的真实样本；没有合适样本则使用按官方文档构造的正反例，标明合成来源。
- 无需 LLM 的夹具应在仓库 CI 中运行；能验证宿主实际配置加载时另行验证，否则明确报告边界，不将直接执行 Hook 宣称为真实宿主测试。

## Acceptance Criteria

- 七宿主按适用性逐一列出测试场景、输入来源、预期输出和诊断事件；正反例在 Windows、Linux、macOS 的既有 CI 路径执行。
- 每个支持事件的宿主配置实际调用诊断入口；日志关闭不写、开启的分类正确、隐私和非阻塞回归通过；原有功能与格式不回退。
- 对真实宿主无模型验证逐项记录尝试、结果与未验证原因；不要求用户购买服务或连接模型。

## External Facts

- Depends on external facts: yes
- Source: https://docs.github.com/en/copilot/reference/hooks-reference
- What it settled: Copilot CLI event names and payloads are surface-specific and must not be inferred from another host.
- Source: https://geminicli.com/docs/hooks/reference/
- What it settled: Gemini uses its own tool event names and JSON response contract.
- Source: https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/experimental/hook-protocol/README.md
- What it settled: dsh applies the hook protocol through a declared bridge; tests must cover the bridge rather than claim native parity.

## In Scope

## Out of Scope

- 使用真实 LLM 执行对话、提交私人原始日志、声称未运行的真实宿主验收。

## Risks / Deferred Items

## Open Questions
