# 工作树复用时明确告知用户

> Task version: v1
> Status: completed

## Goal

复用工作树后，让用户从聊天中知道发生了复用以及工作区位置。

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- 用户要求复用工作树时明确告知。
- 自动入口调用交接脚本，成功时输出交接信息。工具输出不一定被用户看到。
- 现有交接还有显式调用、恢复和原任务接续，需按事实区分。

## Requirements

- 复用成功后输出复用状态、实际工作树路径和当前分支，要求 Agent 立即向用户转告。
- 覆盖自动选择、显式交接和原任务接续，接续时准确说明已有工作区。
- 仅在核实成功后告知，保持现有所有权、基线与失败处理。
- 核对五个受支持 Agent 的入口，无法自动展示工具输出时由 Agent 转告。

## Acceptance Criteria

- 自动复用和显式交接成功时，输出能区分复用与新建，包含工作树路径和分支，Agent 指引要求向用户告知。
- 新建及交接失败不会误报复用成功，原任务接续按实际状态描述工作区。
- 回归真实 Git 交接成功和失败，核对 Claude Code、Codex、CodeBuddy、dsh、Trae 五个入口。

## External Facts

- Depends on external facts: no
- Why not: 仓库内 `hooks/start-worktree` 和 `hooks/reuse-worktree` 包含需要核对的入口。

## In Scope

- TaskFlow 插件的工作树结果、Agent 提示和回归验证。

## Out of Scope

- 改变复用资格、占用状态或基线保护的语义。
- 每次复用前要求用户确认。

## Risks / Deferred Items

- 宿主及模型决定聊天输出，需区分脚本和真实聊天的验证证据。

## Open Questions

- 无。用户已同意复用成功后告知路径与分支，覆盖自动复用、显式交接和原任务接续。
