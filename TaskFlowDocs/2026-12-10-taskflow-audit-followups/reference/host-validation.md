# 五宿主验收记录

2026-12-10，Windows Git Bash。本轮确认每个受支持宿主的 SessionStart、UserPromptSubmit、PreToolUse 配置均调用共享实现。事件夹具证明适配器所使用的事件格式能执行共享检查。真实 Codex 唤醒另留运行记录。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 连接 `session-start`、`prompt-reminder` 和 `capability-gate`。Windows 启动与写入夹具使用对应事件格式，验证基础工作区拒绝和已授权文档路径放行；本次未重装或重跑实际 Claude Code 会话。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 的 Windows 启动命令、基础工作区写入拒绝和无状态接续夹具通过。真实 Codex 在 12:02 启动隔离验收并以退出码 0 完成实际研究记录的两窗口回放。
- 真实唤醒运行记录：[单次回放](codex://threads/01a25e1d-efca-70a2-ac71-55d1b7a75dd8)。可观察的编辑事件可被钩子检查。嵌套写入及 shell 通过明确的工作区预检处理，实际宿主未观察到的操作仍无自动拒绝证据。

## host-coverage/codebuddy

- Evidence: `hooks/hooks-codebuddy.json` 连接三处共享脚本。使用共同的会话与编辑事件格式复核项目选择、已授权路径和拒绝结果；本机未运行 CodeBuddy 会话。

## host-coverage/dsh

- Evidence: `dsh/index.js` 与 `hooks/hooks-dsh.json` 路由到共享脚本。dsh 的小写写入、`apply_patch` 和阶段能力事件使用现有宿主夹具。本机未运行 dsh 会话。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 的会话、提示和写入触发器保留共享入口。依共同事件格式运行目标选择和预检；本机未运行 Trae 会话。

## 真实数据隔离回放

- 首轮保留 11 月 27 日至 29 日的缺口，父任务读回 partial。Codex 实际唤醒后补齐 11 月 23 日至 29 日窗口，读回 1 条选定的公开 CI 运行。
- 第二窗口覆盖 11 月 30 日至 12 月 3 日，读回 6 条选定运行，含成功和失败。父任务同时读回两个 complete，调度回执为 ended，两轮会话均解除自己的占用。
- 只保留公开样本引用和汇总。样本日期使用 GitHub 提供的 UTC 创建日期，调度关窗以北京时间计算。 [第一窗口](https://github.com/hkwuks/TaskFlow/actions/runs/45936919149) · [第二窗口失败样本](https://github.com/hkwuks/TaskFlow/actions/runs/46667465112) · [第二窗口成功样本](https://github.com/hkwuks/TaskFlow/actions/runs/47061454465)。
- 单次验收日程已通过 Codex 暂停，验证用临时目录已删除。
