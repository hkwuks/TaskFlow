# 五个 Agent 的研究计划验证

2026-12-02 在 Windows 对候选工作树的五份宿主配置读取 `UserPromptSubmit`。按各自的配置调用启动器，向它们发送合成事件，并解码返回的事件和仓库规则路径。功能的通过与拒绝另外通过同一候选版本的 `hooks/task approve` 隔离测试验证。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 的 `run-hook.cmd prompt-reminder` 接受合成事件，返回 `UserPromptSubmit` 和 `CONTRIBUTING.md` 路径。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 的 `commandWindows` 使用同一启动器。合成事件返回 `UserPromptSubmit` 和 `CONTRIBUTING.md` 路径。

## host-coverage/codebuddy

- Evidence: `hooks/hooks-codebuddy.json` 直接通过 Bash 调用 `prompt-reminder`。合成事件返回 `UserPromptSubmit` 和 `CONTRIBUTING.md` 路径。

## host-coverage/dsh

- Evidence: `hooks/hooks-dsh.json` 的 Bash 启动器接收桥接后的合成 `UserPromptSubmit` 并返回 `CONTRIBUTING.md` 路径。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 的 Bash 启动器以工作目录处理未提供 cwd 的合成事件，返回 `UserPromptSubmit` 和 `CONTRIBUTING.md` 路径。

这些证据覆盖配置与启动器的调用。当前终端有 Claude Code 和 Codex 命令，先前两者的实际会话探针遇到认证限制，当前终端未找到 CodeBuddy、dsh 或 TRAE 命令。未得到五个 Agent 各自运行新计划的端到端会话证据。
