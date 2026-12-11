# 默认仓库规则的五宿主验证

2026-12-11 在 Windows 运行 Git Bash。隔离夹具从无 Git 的聊天目录发送提交事件，再显式指定含空格的目标项目目录。五种合成事件均提示使用共享预检。该验证覆盖接线及启动器，真实应用进程的事件派发不包含在此次验证内。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 的提交事件接到 `run-hook.cmd prompt-reminder`。使用相同启动器回放携带 cwd 的事件，得到目标项目预检指引。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 的提交入口共享 `prompt-reminder`。Windows 冒烟使用清单里的实际 `commandWindows` 启动命令，并通过了启动、参数和写入钩子检查。
- 真实仓库回放从原 `sm` 聊天的仓库外工作目录执行 `repo-rules preflight --root <sm-root>`，返回 CONTRIBUTING.md、CODE_STYLE.md 的模板入口。操作为只读。

## host-coverage/codebuddy

- Evidence: `hooks/hooks-codebuddy.json` 的 Bash 入口消费携带 cwd 的合成事件，并给出相同预检指引。

## host-coverage/dsh

- Evidence: `hooks/hooks-dsh.json` 的启动路径接收桥接端的 UserPromptSubmit 形态。用同一事件封装与启动器回放，返回目标项目预检指引。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 的启动路径收到省略 cwd 的合成事件后，回退到进程工作目录并返回显式目标预检指引。
