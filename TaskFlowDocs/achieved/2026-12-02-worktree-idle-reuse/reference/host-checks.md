# 五个 Agent 的工作树入口验证

候选代码在同一个隔离的 Windows Git 仓库运行。每个配置使用独立的 SessionStart 身份，经声明的 Bash 或 Windows 启动器执行工作树登记。随后用共享的 `worktree-owner release` 释放该身份，逐次读回 `occupied` 和 `released`。完整宿主会话属于另一个验证层级。本次结果覆盖随插件交付的入口和共享动作。

## host-coverage/claude-code

- Evidence: 读取 `hooks/hooks.json` 的 SessionStart Bash 配置，执行 `run-hook.cmd session-start` 的 Bash 路径。输入含会话和工作目录，读取 JSON 输出成功，工作树登记并释放成功。

## host-coverage/codex

- Evidence: 读取 `hooks/hooks-codex.json` 的 `commandWindows` 配置，实际从 PowerShell 委托给 `run-hook.cmd session-start`。Windows 启动后的回执、会话登记及释放均成功。

## host-coverage/codebuddy

- Evidence: 读取 `hooks/hooks-codebuddy.json` 配置，以对应环境执行配置指定的 Bash `session-start`。验证 JSON 输出、登记和释放。

## host-coverage/dsh

- Evidence: 静态核对 `dsh/index.js` 加载 `hooks/hooks-dsh.json`，并通过 `node --check dsh/index.js`。使用配置指定的 Bash 包装器运行 SessionStart 夹具，验证会话登记和释放。

## host-coverage/trae

- Evidence: 读取 `hooks/hooks-trae.json` 配置并使用对应 Bash 包装器。按从工作目录定位的回退路径运行无 `cwd` 事件，验证会话登记和释放。
