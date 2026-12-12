# 修复 Codex 工作树入口指引和 Action 兜底目录一致性

> Task version: v1
> Status: completed

## Goal

让 Agent 默认通过 TaskFlow 在原聊天准备工作树。需要用户从 Codex 触发时，项目 Action 在同一个目标目录执行。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- TaskFlow 1.3.5 在原 digdig 聊天获准后，于项目根调用 `task-workspace start`。一次复用，另一次直接在项目 `.worktrees` 新建。原聊天随后附加两条路径。
- 主技能已提供直接入口，运行参考的 Codex desktop 行仅列出项目 Action，容易被解读成唯一入口。
- 直接入口识别项目现有 `.worktree` 和显式目录。Action 的目标、创建和验收原来都写死在 `.worktrees`，本地请求也保存在那里。
- 在独立临时 Git 仓库验证了项目内的本地请求目录可由其自身的忽略规则保持未跟踪。

## Requirements

1. Codex 原聊天从主检出直接启动。需要额外权限时使用宿主正常审批；确需用户触发时再使用 Action。在返回后核对并附加实际路径。
2. Action 在准备时按直接入口的规则确定工作树父目录，写入请求。运行和状态核验均使用该目录。
3. 请求放在项目内已忽略的目录。项目只使用 `.worktree` 或自定义目录时，准备请求仍可进行。
4. 旧请求缺少目录时要求重新准备。升级、查询和重新准备都保留旧请求与现有工作树。

## Acceptance Criteria

- 直接入口继续遵循原有基线、会话占用、归档复用和目录校验规则。
- 默认 `.worktrees`、仅有 `.worktree` 和显式目录都能完成 Action 的准备、运行和回读。点击时即便环境里的目录配置变化，也使用已经确认的请求。
- 请求和本地元数据不出现在 Git 的待提交路径里。拒绝不安全的目录、重定向路径和位置冲突。
- 旧请求提示重新准备且不触发创建。已经创建并可核实的工作树仍可继续使用。
- Claude Code、Codex、CodeBuddy、dsh 和 Trae 的共享入口继续可用。

## External Facts
- Depends on external facts: no
- Why not: 需求由 `hooks/start-worktree`、`hooks/codex-worktree-action` 和本地用例确定。同一聊天的记录用于核对实际调用顺序。

## In Scope

TaskFlow 插件自己的共享 Hook、Codex 兜底请求、入口指引和针对性回归。

## Out of Scope

更改 Codex 宿主权限、安装或删除项目 Action、迁移历史请求、验收原生菜单端到端待办、发布。

## Risks / Deferred Items

项目目录可写且 Git 元数据只读时，准备请求仍需可用。已配置的项目 Action 原生菜单实测由 TF-20261211-9b4151 保留。

## Open Questions

无。
