# Plan — Codex 项目 Action 创建 TaskFlow 工作树
> Task version: v1
> Status: in_progress

## Spec Pointers

- `spec.md` 的接口、状态不变式与错误处理。

## Reference Pointers

- [Codex 本地环境和 Actions](https://learn.chatgpt.com/docs/environments/local-environment#actions)
- [Codex 环境配置外部编辑请求](https://github.com/openai/codex/issues/41348)
- `hooks/task-workspace`、`hooks/start-worktree`、`hooks/branch-base`、`hooks/worktree-owner`、`hooks/worktree-entry`。

## Related Tasks

- 与工作树占用、归档复用和子项目声明共用现有入口。当前 Todo 为 TF-20261211-d8473c。

## Skills / Tools Used

- [PRD] Declared `spec-driven-development` — purpose: 将操作需求改写为可验收的行为；outcome: succeeded；incorporated: 真实点击、会话错配、重试和接续的验收分项。
- [Spec] Declared `spec-driven-development` — purpose: 定义调用双方的接口与失败语义；outcome: succeeded；incorporated: 请求、终端执行、工作树回执和既有占用账本的边界。
- [Plan] Declared `planning-and-task-breakdown` — purpose: 从接口和依赖拆出可独立核验的步骤；outcome: succeeded；incorporated: 先验证请求闭环，再登记 Action，最后完成真实工作流。
- [Test] Declared `test-driven-development` — purpose: 规划能观察真实副作用的失败先行场景；outcome: succeeded；incorporated: 同会话重复点击、不同会话错配、基线拒绝和中断恢复的断言。

## Capability Contributions

- [PRD] `spec-driven-development` | prd.md#Acceptance Criteria | 以 Git 路径、用户动作和并发可观测结果写验收条件。
- [Spec] `spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 定义请求、用户执行与接续校验之间的生产和读取契约。
- [Plan] `planning-and-task-breakdown` | plan.md#Step 2 — 项目 Action 一次登记 | 依请求闭环、宿主登记、真实验收排列可独立验证的步骤。
- [Test] `test-driven-development` | plan.md#Step 1 — 请求和接续闭环 | 先加会失败的错配与重复创建断言，再完成实现。

## Preconditions

- [x] 核对 `TaskFlowDocs/repository-docs/index.md`、`CONTRIBUTING.md`、`CODE_STYLE.md` 和 README 的工作树规则。当前无本机 personal.md。
- [x] 上游 `main` 核验为 `418628d5224d7887c85da0a596fbd22769807e76`；独立分支为 `feature/2026-12-11-codex-worktree-action`。工作树从已释放的归档工作树通过管理入口复用。
- [x] 适用范围是 TaskFlow 插件 `hooks/` 和 `skills/taskflow/`。按仓库规则逐宿主验证。
- [x] 已按用户要求准备独立英文草稿 PR。`TaskFlowDocs/2026-12-11-codex-worktree-action/` 提供任务索引，范围限 Action 命令、文档和回归，目标为 `hkwuks/TaskFlow` 的 `main`。验证及开放验收列在下方，CI 结果由草稿 PR 补录。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 在 Claude Code 入口夹具验证默认 task-workspace 路由，记录项目 Action 属于 Codex 原生操作。
- host-coverage/codex: Step 3 | 验证 Codex 入口并记录 Windows 原聊天中真实点击、Git 登记及关联结果。
- host-coverage/codebuddy: Step 3 | 在 CodeBuddy 入口夹具验证默认 task-workspace 路由，记录项目 Action 属于 Codex 原生操作。
- host-coverage/dsh: Step 3 | 在 dsh 入口夹具验证默认 task-workspace 路由，记录项目 Action 属于 Codex 原生操作。
- host-coverage/trae: Step 3 | 在 Trae 入口夹具验证默认 task-workspace 路由，记录项目 Action 属于 Codex 原生操作。

## Plan Review

- Verdict: sound
- Coverage: A1 由 Step 2 的已有 Action 保留验证覆盖。A2 的 Git 状态和原聊天回执由 Step 1、Step 3 覆盖。A3 和 A4 由 Step 1 的选择、失败和并发用例覆盖。A5 由 Step 3 的 CI 和五宿主证据覆盖。
- Verifiability: Step 1 的输出必须与真实或受控 Git 登记对照，检查请求准备前后、副作用和失败时的保存。Step 2 从已有两个 Action 的环境取样，原生登记后核对原动作和新命令。Step 3 在真实聊天收集点击前后的路径、分支和关联结果，并单列无法观察的系统或宿主。
- Layer ownership: 请求、占用和核验留在 TaskFlow；Action 保存与点击由 Codex 负责。测试使用原有 Git 与 TaskFlow 证据作为独立断言，接续逻辑不会靠修改测试输入让错误状态通过。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-11 15:33 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: a821cd4deb389074c3610a744d74b36b8ae5533f

## Steps

### Step 1 — 请求和接续闭环

- Goal: 实现受用户点击触发的同仓库请求运行和验证，沿用现有基线、复用和占用逻辑。
- Dependencies: 项目解析、branch-base、task-workspace、worktree-owner 和 worktree-entry。
- Files: `hooks/task-workspace`、相关入口及测试。
- Implementation checklist:
  - [x] 先用回归场景证明请求误选、并发和中断重进需要明确处理。
  - [x] 实现准备、选择、执行与回执核验，统一使用原聊天占用 ID。
- Acceptance: 真实或受控 Git 证据表明准备不建分支，失败留单，重复执行不多建 checkout。
- Verification: 运行新增的入口专项测试及现有工作树候选、占用与复用回归。记录失败先行和修复后结果。
- Rollback: 停用新请求入口；用正常 TaskFlow 流程管理已成功准备的工作树。
- Status: done

### Step 2 — 项目 Action 一次登记

- Goal: 通过原生配置登记 TaskFlow Action 并保留同项目已有操作。
- Dependencies: Step 1；本机可访问的 Codex 项目 Action。
- Files: `hooks/README.md`、`skills/taskflow/SKILL.md`、`skills/taskflow/references/runtime.md`、命令输出入口。
- Implementation checklist:
  - [x] 提供用于原生 Action 的稳定命令及 Windows 和 Unix 说明。
  - [ ] 确认配置、重新打开原聊天和默认 shell 行为，并记录支持边界。
- Acceptance: 同一 Action 能处理两个先后准备的任务；原操作和环境条目保留。
- Verification: 在已有其他 Action 的环境登记并重新读取配置，验证命令及项目范围；用两个请求核对命令没有任务专属参数。
- Rollback: 在 Codex 原生界面移除本 Action。
- Status: in_progress

### Step 3 — Codex 原聊天与五宿主验收

- Goal: 证明原聊天直接取得工作树，并补齐可自动执行的回归。
- Dependencies: Step 1、Step 2，真实操作时用户点击。
- Files: `hooks/smoke-test`、专项测试和本任务 `reference/`。
- Implementation checklist:
  - [x] 将专项入口与真实 Git 接续用例接入 Bash smoke 和 Windows smoke。
  - [ ] 在 Windows Codex 记录原聊天、点击前后 Git 登记、TaskFlow 占用和现有工作树附件。
  - [x] 按五宿主规则记录现有入口与专属 UI 能力边界。
- Acceptance: 符合 A2 和 A5，原聊天工具在核实过的目录继续，验收证据区分模拟和真实宿主。
- Verification: `bash hooks/smoke-test` 的相应项、Skill 格式检查、`git diff --check`、真实 Codex Git 状态与附件对照。若没有 UI 或用户点击，标记未验收。
- Rollback: 原生 Action 移除；重新从既有入口准备符合条件的工作树。
- Status: in_progress

## Checkpoints

- Todo、独立分支和基线已登记。先通过计划批准，再开始代码与测试写入。

## Verification / Review

- 2026-12-11 Step 2: 已验证项目设置保存后，原聊天命令菜单可运行原生测试 Action。实际命令和既有操作保留还需验收。

- Windows 启动器执行 `test-codex-worktree-action --integration` 通过。真实夹具在项目 .worktrees 中直接新建并核验，重复调用返回同一工作树。覆盖准备无 Git 变更、明确会话命中、缺 ID 时选择、错误选择、互斥、失败重试、基线改写、冲突路径及原聊天清理。
- `test-host-parity`、Skill 格式检查与 `git diff --check` 通过。真实新建和重复运行的集成场景已接入 CI 使用的 smoke，三平台 CI 尚未运行。
- Windows 真实集成终端直接创建原项目试验工作树并关联原聊天。应用保存配置后，原聊天命令菜单可以运行原生测试 Action。实际工作树命令从该入口的整链验收、已有 Actions 保留和顶部按钮仍待验证。见 `reference/host-results.md`。
- host-coverage/claude-code: verified | reference/host-results.md
- host-coverage/codebuddy: verified | reference/host-results.md
- host-coverage/dsh: verified | reference/host-results.md
- host-coverage/trae: verified | reference/host-results.md

## Change Log

- 2026-12-11 v1 — 记录项目一次登记、会话选择、失败保留及接续要求。
- 2026-12-11 v1 — 实现和验证共享工作区入口的 Action 分支，完成终端试验，记录原生入口差异。
- PR #169 的 Ubuntu 冒烟发现两个 Action 脚本未进入文档清单，已同步两处文件清单。

## Follow-ups

- 按用户要求以独立草稿 PR 开始评审。实际 Action 的整链验收和现有操作保留通过后，再办理验收归档、正式评审和发布。

## Version History

- v1 — 初版规划。
