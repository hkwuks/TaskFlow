# v3 阶段能力的五宿主验证

2026-12-02，在 Windows Git Bash 按候选工作树的各宿主配置核对 PreToolUse 和 PostToolUse 的匹配规则及启动器。隔离仓库都先选择一个模拟阶段能力，再发送辅助检索、预选调用与未再次选中的同名调用三组合成事件。账本只出现预选调用的一条成功记录。用真实 TaskFlow 批准与更正命令另行验证误标拒绝、保留声明、重新批准和共享工作树占用限制。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 的 Windows 启动器处理合成 PreToolUse 和 PostToolUse。只记录预选能力。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 的 `commandWindows` 路径处理两类事件。只记录预选能力，Windows 冒烟也验证了启动器参数和可观察首写。

## host-coverage/codebuddy

- Evidence: `hooks/hooks-codebuddy.json` 的直接 Bash 调用处理两个合成事件。额外的检索结果未成为阶段证据。

## host-coverage/dsh

- Evidence: `hooks/hooks-dsh.json` 的 Bash 桥接路径处理两类合成事件。共用阶段测试另验证小写 skill 的实际名称取值与 MCP 归属。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 的 Bash 启动器处理两类合成事件。事件带有效会话与调用身份时只记录预选能力。宿主缺少这类身份时使用共用的显式声明。

验证范围是候选配置和合成事件。五个真实宿主会话的端到端行为仍需各自环境验证。
