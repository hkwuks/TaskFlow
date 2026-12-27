# 隔离 Copilot 插件发布目录并恢复 Codex hooks 注册
> Task version: v1
> Status: completed

## Goal

让 Copilot 从独立子目录安装，避免 Codex 错选清单。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

Codex 0.170.0 优先选择根目录 Agent Plugins 清单，但不加载该类插件的 hooks。

## Requirements

- 保留现有插件标识和同一发布标签。
- 使用唯一的共享 Skill 与 hook 脚本源，不改 Gemini 和其他宿主入口。

## Acceptance Criteria

Copilot 包能从专用 marketplace 安装，hook 能 resolve 到包内脚本；Codex 不再误读根清单。

## External Facts

- Depends on external facts: yes
- Source: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference
- What it settled: Copilot marketplace 支持插件子目录；命名空间固定 hook 入口。

## In Scope

插件组装、版本和发布校验、安装说明及回归。

## Out of Scope

发布、旧标签迁移、用户安装、外部投稿及 worktree 路由。
