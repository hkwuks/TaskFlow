# 五个 Agent 的仓库规则提醒验证

2026-12-02，Windows，Git Bash。检查仓库各宿主配置中的
`UserPromptSubmit`，分别调用配置对应的 TaskFlow 启动路径。在含空格的
隔离 Git 目录中只创建一份无敏感内容的贡献规范。每次解码 hook 回复
并核对事件名和贡献规范路径。以下五项为启动器及合成事件的覆盖。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 的 `run-hook.cmd prompt-reminder` 在合成事件下回复贡献规范路径。
- 真实 Claude Code 2.1.311 使用候选插件的独立探针遇到认证错误。没有得到实际投递证据。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 的 `commandWindows` 启动器在合成事件下回复贡献规范路径。也验证了 Windows 冒烟中的命令和启动参数。

- Codex CLI 0.167.2 的只读隔离探针输出认证提示，35 秒未返回并结束探针。未观察候选 hook 的实际投递。

## host-coverage/codebuddy

- Evidence: `hooks/hooks-codebuddy.json` 的 Bash 启动路径在合成事件下回复贡献规范路径。当前终端未找到 CodeBuddy Code CLI。

## host-coverage/dsh

- Evidence: `hooks/hooks-dsh.json` 采用桥接后的 `UserPromptSubmit`，候选启动器用对应合成事件回复贡献规范路径。当前终端未找到 dsh，未观察其桥实际派发。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 的启动路径收到不带 cwd 的合成事件时，以当前工作目录定位隔离仓库并回复贡献规范路径。未观察 TRAE 实际宿主派发。
