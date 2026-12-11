# Codex 项目 Action 创建 TaskFlow 工作树
> Task version: v2
> Status: completed

## Goal

在已经打开的 Codex 聊天中，由 TaskFlow 准备工作树请求，用户点击项目 Action 后直接在 Git 仓库的 `.worktrees` 创建或复用，最后由原聊天验证和接续。

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- Codex 既有聊天可能要求 Agent 在宿主管理目录创建工作树。Benchmark 聊天曾先创建再跨盘复制和修复登记，用户明确要求新工作树一次写到项目目标目录。
- TaskFlow 已有基线检查、空闲工作树复用、会话占用及正式续跑校验。新增流程复用这些检查，在用户触发之前只准备请求。
- Action 是 Codex 的项目级操作。其终端能否取得原聊天 ID 要按实际宿主核实，缺失时仍须防止混用请求。

## Requirements

1. 项目可以按需登记一次 Action，保留已有环境和操作。同一操作供后续任务复用。
2. Agent 为当前聊天准备具体的 Git 仓库、TaskFlow 子项目、待建分支、所选基线及会话关联。点击 Action 前终端不执行工作树创建。
3. Action 优先匹配可取得的当前聊天 ID。无法区分多个请求时，列出分支和基线并等待用户选择。能够取得聊天 ID、但没有对应请求时提示回原聊天准备。
4. 由既有 `task-workspace start` 检查基线并直接落在项目 `.worktrees`，随后原聊天验证工作树、关联现有 checkout 并继续规划。新任务计划文档始终在工作树验证后写入。
5. 基线变化、检查失败或进程中断时保留请求和原因。下一次重验后再试，已创建的只核验和接续，现有分支有冲突时保留原状。

## Acceptance Criteria

- A1. 用稳定命令处理不同请求，原聊天菜单可执行已保存的测试探针。保留已有环境与 Action 的完整实测转 TF-20261211-9b4151。
- A2. 准备前后无新 Git 分支或工作树。Windows 原聊天集成终端和 Git 夹具验证正式命令在项目 `.worktrees` 创建并返回可核实的记录。正式原生菜单执行后的接续由 TF-20261211-9b4151 验证。
- A3. 两个聊天分别命中自己的请求。缺 ID 时明确选择，已知 ID 没有对应请求时不会消费其他请求。
- A4. 基线失败留单且不创建。中断后核验已有结果，并发至多创建一次。
- A5. Action 和原有启动入口纳入 CI，记录五个 Agent 的宿主边界。正式原生菜单整链转 TF-20261211-9b4151。

## External Facts

- Depends on external facts: yes
- Source: https://learn.chatgpt.com/docs/environments/local-environment
- What it settled: Action 属于项目并在用户点击后进入集成终端，可配置平台专用命令。
- Source: https://github.com/openai/codex/issues/41348
- What it settled: 环境文件标为生成产物，外部编辑和刷新尚无官方契约，因此使用原生登记入口，TaskFlow 提供稳定命令。

## In Scope

- TaskFlow 插件的 Action 接入、请求准备与核验、操作说明及回归测试。由用户决定是否对项目启用。

## Out of Scope

- Codex 宿主策略、临时工作树迁移、全局工作树根目录、远程自动点击、发布和现有项目历史迁移。

## Risks / Deferred Items

- 原生命令菜单跑过探针，正式命令通过真实集成终端和 Git 夹具。两类成果分别记录。TF-20261211-9b4151 保持未完成，继续验证正式菜单运行、二次接续、已有环境和操作保留。

## Open Questions

- 产品行为已确认。实测结果按步骤记录，尚未验证的宿主能力保留待确认。
