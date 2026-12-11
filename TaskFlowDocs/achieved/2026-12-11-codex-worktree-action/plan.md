# Plan — Codex 项目 Action 创建 TaskFlow 工作树
> Task version: v2
> Status: completed

## Spec Pointers

- `spec.md` 的接口、状态不变式与错误处理。

## Reference Pointers

- [Codex 本地环境和 Actions](https://learn.chatgpt.com/docs/environments/local-environment#actions)
- [Codex 环境配置外部编辑请求](https://github.com/openai/codex/issues/41348)
- `hooks/task-workspace`、`hooks/start-worktree`、`hooks/branch-base`、`hooks/worktree-owner`、`hooks/worktree-entry`。

## Related Tasks

- TF-20261211-d8473c 对应 PR #169。TF-20261211-9b4151 继续完成正式原生菜单整链验证，现为未完成待办。

## Skills / Tools Used

- [PRD] Declared `request_user_input_async` — purpose: 与用户确认交付及后续验证范围；outcome: succeeded；incorporated: 用户批准先合已实测部分，将原生整链留在未完成待办。
- [Spec] Unaided — considered: architecture and design.
- [Plan] Unaided — considered: work breakdown.
- [Test] Unaided — considered: testing strategy.

## Capability Contributions

- [PRD] `request_user_input_async` | prd.md#Acceptance Criteria | 切分 A1、A2、A5 的实际证据与正式菜单整链待办。

## Version Inheritance

- prd.md:5 | retained | prd.md#Goal
- prd.md:19 | retained | prd.md#Requirements
- prd.md:21 | retained | prd.md#Requirements
- prd.md:22 | retained | prd.md#Requirements
- prd.md:23 | retained | prd.md#Requirements
- prd.md:24 | retained | prd.md#Requirements
- prd.md:25 | retained | prd.md#Requirements
- prd.md:27 | revised | prd.md#Acceptance Criteria | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- prd.md:29 | revised | prd.md#Acceptance Criteria | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- prd.md:30 | revised | prd.md#Acceptance Criteria | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- prd.md:31 | retained | prd.md#Acceptance Criteria
- prd.md:32 | retained | prd.md#Acceptance Criteria
- prd.md:33 | revised | prd.md#Acceptance Criteria | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- prd.md:43 | retained | prd.md#In Scope
- prd.md:45 | retained | prd.md#In Scope
- prd.md:47 | retained | prd.md#Out of Scope
- prd.md:49 | retained | prd.md#Out of Scope
- prd.md:51 | revised | prd.md#Risks / Deferred Items | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- prd.md:53 | revised | prd.md#Risks / Deferred Items | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- spec.md:4 | revised | spec.md#Objective and Success Criteria | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- spec.md:8 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:10 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:11 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:12 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:14 | retained | spec.md#Project Structure / Affected Files
- spec.md:16 | retained | spec.md#Project Structure / Affected Files
- spec.md:17 | retained | spec.md#Project Structure / Affected Files
- spec.md:18 | retained | spec.md#Project Structure / Affected Files
- spec.md:20 | retained | spec.md#Interfaces, Data Flow, and Contracts
- spec.md:22 | retained | spec.md#Interfaces, Data Flow, and Contracts
- spec.md:23 | retained | spec.md#Interfaces, Data Flow, and Contracts
- spec.md:24 | retained | spec.md#Interfaces, Data Flow, and Contracts
- spec.md:25 | retained | spec.md#Interfaces, Data Flow, and Contracts
- spec.md:29 | retained | spec.md#Invariants and Compatibility
- spec.md:31 | retained | spec.md#Invariants and Compatibility
- spec.md:32 | retained | spec.md#Invariants and Compatibility
- spec.md:33 | retained | spec.md#Invariants and Compatibility
- spec.md:35 | retained | spec.md#Validation and Error Semantics
- spec.md:37 | retained | spec.md#Validation and Error Semantics
- spec.md:38 | retained | spec.md#Validation and Error Semantics
- spec.md:40 | revised | spec.md#Code and Test Constraints | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- spec.md:42 | revised | spec.md#Code and Test Constraints | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- spec.md:43 | revised | spec.md#Code and Test Constraints | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- spec.md:45 | retained | spec.md#Design Decisions and Alternatives
- spec.md:47 | retained | spec.md#Design Decisions and Alternatives
- plan.md:67 | revised | plan.md#Step 1 — 请求和接续闭环 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:73 | revised | plan.md#Step 1 — 请求和接续闭环 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:74 | revised | plan.md#Step 1 — 请求和接续闭环 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:75 | revised | plan.md#Step 1 — 请求和接续闭环 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:80 | revised | plan.md#Step 2 — 项目 Action 一次登记 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:86 | revised | plan.md#Step 2 — 项目 Action 一次登记 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:87 | revised | plan.md#Step 2 — 项目 Action 一次登记 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:88 | revised | plan.md#Step 2 — 项目 Action 一次登记 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:93 | revised | plan.md#Step 3 — Codex 原聊天与五宿主验收 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:99 | revised | plan.md#Step 3 — Codex 原聊天与五宿主验收 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:100 | revised | plan.md#Step 3 — Codex 原聊天与五宿主验收 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:101 | revised | plan.md#Step 3 — Codex 原聊天与五宿主验收 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。
- plan.md:102 | revised | plan.md#Step 3 — Codex 原聊天与五宿主验收 | 当前实测证据保留，正式原生菜单的未完成验证由 TF-20261211-9b4151 接续。

## Preconditions

- [x] 核对 `TaskFlowDocs/repository-docs/index.md`、`CONTRIBUTING.md`、`CODE_STYLE.md` 和 README 的工作树规则。当前无本机 personal.md。
- [x] 上游 `main` 核验为 `418628d5224d7887c85da0a596fbd22769807e76`；独立分支为 `feature/2026-12-11-codex-worktree-action`。工作树从已释放的归档工作树通过管理入口复用。
- [x] 适用范围是 TaskFlow 插件 `hooks/` 和 `skills/taskflow/`。按仓库规则逐宿主验证。
- [x] 已按用户要求准备独立英文草稿 PR。`TaskFlowDocs/2026-12-11-codex-worktree-action/` 提供任务索引，范围限 Action 命令、文档和回归，目标为 `hkwuks/TaskFlow` 的 `main`。验证及开放验收列在下方，CI 结果由草稿 PR 补录。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 通过路由夹具核对原有入口。
- host-coverage/codex: Step 3 | 核对 Windows 启动器、实际 Git 结果和原聊天集成终端试验。原生正式 Action 由 TF-20261211-9b4151 验收。
- host-coverage/codebuddy: Step 3 | 通过路由夹具核对原有入口。
- host-coverage/dsh: Step 3 | 通过路由及宿主一致性夹具核对原有入口。
- host-coverage/trae: Step 3 | 通过路由夹具核对原有入口。

## Plan Review

- Verdict: sound
- Coverage: 三步核对请求和 Git、可复用的登记命令、真实终端和五宿主。正式原生整链作为 TF-20261211-9b4151。
- Verifiability: 用 Git 登记和回执作为副作用证据；区分真实终端和原生探针；对照代码 SHA 核验 Hooks。
- Layer ownership: TaskFlow 负责工作树和回执，Codex 原生层负责配置和点击。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-11 23:06 +0800
- Approved version: v2
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 30b65d39989bc448e78494d6dfd1ab9fa1b12474

## Steps

### Step 1 — 请求和接续闭环

- Goal: 核对请求分离、互斥及工作树接续。
- Implementation checklist:
  - [x] 覆盖准备无 Git 副作用、错配、失败保留和重试回执。
- Acceptance: A2 的准备行为、A3 和 A4。
- Verification: v1 的真实 Git 夹具证据保留，合入新 main 后相同集成测试通过。
- Rollback: 回退 Action CLI。
- Status: done

### Step 2 — 项目 Action 一次登记

- Goal: 同一命令处理不同请求，记录实测的原生配置入口。
- Implementation checklist:
  - [x] 复核 Windows 与 Unix 启动器命令；记录原生菜单探针的实测情况。
- Acceptance: 已登记命令可复用，原生设置保存后菜单能运行探针。正式 Action 和原有配置保留待 TF-20261211-9b4151。
- Verification: `reference/host-results.md`。
- Rollback: 从原生环境移除新增 Action。
- Status: done

### Step 3 — Codex 原聊天与五宿主验收

- Goal: 核对真实终端创建及接续证据、五宿主和 CI。
- Implementation checklist:
  - [x] 记录真实集成终端的 Git 和原聊天附件及五宿主证据。
  - [x] 已核对最新代码提交的 Ubuntu、macOS、Windows Hooks 均通过。
- Acceptance: 当前 A2、A5；正式原生菜单执行和二次接续由 TF-20261211-9b4151 完成。
- Verification: `test-codex-worktree-action --integration`、`reference/host-results.md` 与 GitHub Hooks。
- Rollback: 回退该 Action 的入口与说明。
- Status: done

## Checkpoints

- Todo、独立分支和基线已登记。先通过计划批准，再开始代码与测试写入。

## Verification / Review

- 2026-12-11 Step 3: 新 main 上 Ubuntu、macOS、Windows Hooks 与 Todo 合并审计均通过；原生整链由 TF-20261211-9b4151 继续。

- 原 Windows 集成终端运行正式命令，创建项目内试验工作树并附加原聊天。原生菜单另运行了只输出标记的探针。
- v1 Git 夹具及五宿主证据继续有效。新 main 上的代码 `16b365c7ae4891aa07171e366e88924272fe964b` 已过本地直接创建集成测试，远端 [Hooks](https://github.com/hkwuks/TaskFlow/actions/runs/48808153775) 已通过 Ubuntu、macOS、Windows 冒烟、Todo 与相关检查。
- host-coverage/claude-code: verified | reference/host-results.md
- host-coverage/codex: verified | reference/host-results.md
- host-coverage/codebuddy: verified | reference/host-results.md
- host-coverage/dsh: verified | reference/host-results.md
- host-coverage/trae: verified | reference/host-results.md

## Change Log

- 2026-12-11 v1 — 记录项目一次登记、会话选择、失败保留及接续要求。
- 2026-12-11 v1 — 实现和验证共享工作区入口的 Action 分支，完成终端试验，记录原生入口差异。
- PR #169 的 Ubuntu 冒烟发现两个 Action 脚本未进入文档清单，已同步两处文件清单。

## Follow-ups

- TF-20261211-9b4151 尚未完成，负责在原聊天从原生命令菜单运行实际 Action，记录创建、重复接续、聊天关联以及已有环境与 Action 保留。

## Version History

- v1 — 原批准规划，保存在 `old/v1/`。
- v2 — 用户确认 PR #169 按已实测范围合并，原生整链保留为未完成待办。

## Pull Request

- Summary and scope: #169 交付已测的 Codex 项目 Action 命令、请求工作流、实际终端创建与 Git 夹具。
- Base and target: hkwuks/TaskFlow main @ 41a72c7，CI 运行与结果见 Verification / Review。
- Review boundaries: 用户同意按已实测范围合并，正式原生菜单端到端验收在 TF-20261211-9b4151，保持未完成。
