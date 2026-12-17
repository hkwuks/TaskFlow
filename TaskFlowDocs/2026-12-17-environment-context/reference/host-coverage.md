# 宿主覆盖证据

## host-coverage/claude-code

- Evidence: `hooks/test-environment-context` 检查 SessionStart、UserPromptSubmit 接线及合成事件的嵌套上下文；未在真实 Claude Code 会话中验证新插件投递。

## host-coverage/codex

- Evidence: 通过 `hooks-codex.json` 的 `commandWindows` 向 `cmd.exe` 输入合成事件，SessionStart 输出有效上下文，同日 UserPromptSubmit 无重复输出；Windows 测试的命令启动段通过。未在已安装插件的真实桌面会话中验证投递。

## host-coverage/codebuddy

- Evidence: 合成事件和配置接线通过；当前 [官方钩子参考](https://www.codebuddy.ai/docs/cli/hooks) 列出 startup、resume、clear、compact，仓库先前记录的旧版包只观察到 startup；无真实宿主验证。

## host-coverage/dsh

- Evidence: 合成事件验证桥接形状及配置接线；未在真实 dsh 会话中验证投递。

## host-coverage/trae

- Evidence: 合成事件和配置接线通过；仓库运行时记录基于 Trae 文档，未在真实宿主验证。文档所述 SessionStart 仅 startup，cwd 不可得时只能采用进程 cwd。
