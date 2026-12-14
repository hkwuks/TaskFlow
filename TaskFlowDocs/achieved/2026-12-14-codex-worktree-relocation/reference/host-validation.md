# 五宿主验证记录

Windows、Ubuntu 和 macOS CI 在提交 afc605764ac827f14b11c882e0976d190093bd45 全部通过，记录见 https://github.com/hkwuks/TaskFlow/actions/runs/49304002505 。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 和共享 Skill 保留 Claude Code 入口。Windows 集成夹具用 claude-code 会话名验证标准创建、占用与释放。
- Limit: 未在真实 Claude Code 聊天中执行。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 和共享 Skill 接入 Codex。Windows 真实 Git 夹具从默认路径创建、关联、跨盘迁移、repair、重新关联并验证占用；两类中断接续、多会话与目标冲突均验证。CI 另外验证 Codex CLI 标准入口。
- Limit: 真机测试通过显式工具调用完成，没有验证模型在所有后续聊天中都会自主选择迁移流程。

## host-coverage/codebuddy

- Evidence: `.codebuddy-plugin/plugin.json`、`hooks/hooks-codebuddy.json` 接入共享 Skill；Windows 集成夹具用 codebuddy 会话名验证标准创建、占用与释放。
- Limit: 未在真实 CodeBuddy 聊天中执行。

## host-coverage/dsh

- Evidence: `dsh/index.js` 与 `hooks/hooks-dsh.json` 接入共享入口；本地 host-parity 夹具及 CI 中 dsh 会话名的标准创建、占用与释放通过。
- Limit: 未在真实 dsh 聊天中执行。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 和共享 Skill 保留 Trae 入口；Windows 集成夹具用 trae 会话名验证标准创建、占用与释放。
- Limit: 未在真实 Trae 聊天中执行。
