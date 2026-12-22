# Prevent Codex Desktop worktree relocation guidance from triggering in non-Deskto
> Task version: v1
> Status: completed

## Goal

Prevent Codex Desktop worktree relocation guidance from triggering in non-Desktop hosts

## Task Kind

- Kind: defect

## Background / Confirmed Facts

共享 prompt-reminder 无条件注入 Desktop 操作；部署会话来源标识存在歧义，Agent 仍设置 Desktop 标记并创建临时工作树。

## Requirements

- 通用提示不强制 Desktop；明确宿主约束后才使用迁移。普通环境优先复用或直接创建项目内工作树。
- 保留现有 Desktop 迁移、接入和恢复流程；不凭模糊身份猜测。

## Acceptance Criteria

- 七宿主提示及工作树流程回归；部署案例不再收到无条件 Desktop 操作。
- 真正受限的 Desktop 仍可显式迁移；未实测的聊天关联如实记录。

## External Facts

- Depends on external facts: no
- Why not: 判断依据为用户提供的会话记录及仓库内 `hooks/prompt-reminder`、`hooks/start-worktree` 和迁移入口；不假设宿主未公开的行为。

## In Scope

## Out of Scope

## Risks / Deferred Items

## Open Questions
