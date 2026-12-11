# Codex 项目 Action 创建 TaskFlow 工作树
> Task version: v1
> Status: in_progress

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

- A1. 已有本地环境的项目登记 Action 后，原配置和其他 Action 仍可用。下一项任务使用同一 Action，无须改动其命令。
- A2. 请求准备结束时 Git 分支和工作树列表未改变。真实 Codex 点击后，以 Git 登记为准，工作树和分支首次出现于项目 `.worktrees`，原聊天可通过核验继续。
- A3. 两个聊天准备不同分支时分别命中各自的请求。缺少会话 ID 时展示选择，已知会话 ID 缺少对应请求时不会消费另一条。
- A4. 基线落后或不可访问时，分支未创建且请求仍可重试。中断后若工作树已有可信登记，二次点击返回同一个 checkout。双击或并发点击至多建立一次目标。
- A5. Codex Action 入口和现有启动流程纳入 CI。验证 Codex 的真实桌面点击，并记录已支持五个 Agent 的入口和宿主差异。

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

- 真机需要用户启动那次操作。终端接受的平台命令、当前聊天 ID 是否可用，以及附加工作树后的工具工作目录都需采集实际证据。

## Open Questions

- 产品行为已确认。实测结果按步骤记录，尚未验证的宿主能力保留待确认。
