# Codex 工作树 Action 验证记录

## host-coverage/codex

- Evidence: 在原 Windows Codex 聊天打开 PowerShell 集成终端，实测 `CODEX_THREAD_ID` 缺失。Agent 准备唯一试验请求后，`git worktree list --porcelain` 未变化。用户按 Enter 提交与 Action 相同的生成命令。终端报告无符合条件的旧工作树且执行新建；Git 直接登记 `.worktrees/2026-12-11-codex-worktree-action-pilot`，分支为 `chore/2026-12-11-codex-worktree-action-pilot`，基线为 `main@418628d5224d7887c85da0a596fbd22769807e76`。
- Follow-up: TaskFlow 记录了原聊天持有者；两次 Windows 启动器 `action status` 返回同一个 checkout，Git 登记未变。Codex 现有聊天确认试验 checkout 附件为 `managed=false`。
- Native probe: 在设置的 Worktrees → 环境中保存同一个只输出标记的 Action 后，原聊天的 `Ctrl+Shift+P` 命令菜单显示运行项。点击运行后，Windows PowerShell 集成终端在项目根目录输出了测试标记。顶栏与摘要仍无入口。删除临时文件后命令菜单一度保留旧项，经应用保存空配置刷新并清理临时配置。
- Pending: 仍须用实际 TaskFlow Action 在原聊天整链验证工作树创建与重复接续，并确认现有项目 Actions 保留。
- Source: https://learn.chatgpt.com/docs/environments/local-environment#actions

## host-coverage/claude-code

- Evidence: Windows Git Bash 合成夹具中，普通 `task-workspace start` 按原有参数和模拟 Claude Code 会话 ID 传到既有启动入口。未运行真实 Claude Code UI；Codex 项目 Action 不接入 Claude Code。

## host-coverage/codebuddy

- Evidence: Windows Git Bash 合成夹具中，普通 `task-workspace start` 按原有参数和模拟 CodeBuddy 会话 ID 传到既有启动入口。未运行真实 CodeBuddy UI；Codex 项目 Action 不接入 CodeBuddy。

## host-coverage/dsh

- Evidence: Windows Git Bash 合成夹具中，普通 `task-workspace start` 按原有参数和模拟 dsh 会话 ID 传到既有启动入口；既有 dsh 事件的 `test-host-parity` 通过。Codex 项目 Action 不接入 dsh。

## host-coverage/trae

- Evidence: Windows Git Bash 合成夹具中，普通 `task-workspace start` 按原有参数和模拟 Trae 会话 ID 传到既有启动入口。未运行真实 Trae UI；Codex 项目 Action 不接入 Trae。
