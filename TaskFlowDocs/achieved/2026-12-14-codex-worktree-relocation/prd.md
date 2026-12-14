# PRD — Codex 工作树迁移
> Task version: v1
> Status: completed

## Goal
没有可复用工作树时，在 Codex 默认位置创建，然后迁入项目 .worktrees 并由 TaskFlow 管理。

## Task Kind
- Kind: capability

## Background / Confirmed Facts
用户撤回 Action 方案。Windows 上 git worktree move 曾报 Permission denied。

## Requirements
- 优先复用可信释放的项目工作树。
- 新建前核实远端基线，在默认位置创建后迁入项目目录。
- 正常 Git 移动失败时，核实源、目标及写入者后允许文件移动和 Git repair。
- 失败时保留现场，能诊断并恢复，不覆盖已有文件。
- 成功须核实 Git、会话占用及原聊天附件。
- 移除 Action 入口与文档，旧请求保留并提示人工检查。

## Acceptance Criteria
- 自动复用、新建迁移、失败恢复和冲突均有可复核结果。
- 五个已支持 Agent 的行为保持可用。
- 原聊天关联无法验证时不宣称完整成功。

## External Facts
- Depends on external facts: yes
- Source: https://git-scm.com/docs/git-worktree
- What it settled: Git 提供 repair 命令修复移动后的工作树链接。

## In Scope
共享入口、Codex 迁移、宿主提示、测试与文档。

## Out of Scope
删除旧用户请求和未授权清理。

## Risks / Deferred Items
跨盘复制中断与移动后聊天关联需要真机验证。

## Open Questions
无。
