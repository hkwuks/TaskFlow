# 五宿主验证记录

本任务的用户可见通知由共享 TaskFlow Skill 要求 Agent 在聊天中转告。已在 Windows Git Bash 运行工作树 Git 夹具，未对每个宿主执行真实聊天展示验收。

## host-coverage/claude-code

- Evidence: `skills/taskflow/SKILL.md` 给所有 Agent 同一条转告要求。`hooks/hooks.json` 是 Claude Code 入口，`hooks/test-codex-worktree-action` 的五宿主循环检查共享 `task-workspace start` 路由。工作树复用夹具通过。
- Limit: 没有启动真实 Claude Code 聊天检验显示。

## host-coverage/codex

- Evidence: `.codex-plugin/plugin.json` 接入 `hooks/hooks-codex.json` 和共享 Skill。Windows 上 `hooks/test-codex-worktree-action --integration` 覆盖三种目录的新建、旧记录未知、真实复用、原聊天 status 与重复执行。`hooks/test-write-entry` 覆盖原任务接续。
- Limit: Action 测试通过 Git 夹具模拟原聊天，未实测用户点击原生命令菜单及真实聊天渲染。

## host-coverage/codebuddy

- Evidence: `.codebuddy-plugin/plugin.json` 接入共享 Skill 与 `hooks/hooks-codebuddy.json`。五宿主循环检查共享 start 路由，工作树复用夹具通过。
- Limit: 没有启动真实 CodeBuddy 聊天检验显示。

## host-coverage/dsh

- Evidence: `dsh/index.js` 和 `hooks/hooks-dsh.json` 使用共享 Skill 与脚本。五宿主循环检查共享 start 路由，`hooks/test-host-parity` 的 dsh 合成事件夹具通过。
- Limit: 没有启动真实 dsh 聊天检验显示。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 与共享 Skill 的手动安装路径见 `skills/taskflow/references/runtime.md`。五宿主循环检查共享 start 路由，工作树复用夹具通过。
- Limit: 没有启动真实 Trae 聊天检验显示。
