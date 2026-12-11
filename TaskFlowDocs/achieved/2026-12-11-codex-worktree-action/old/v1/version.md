# Archived Version v1 — Plan — Codex 项目 Action 创建 TaskFlow 工作树
> Task: 2026-12-11-codex-worktree-action
> Version: v1
> Status: superseded
> Archived: 2026-12-11 23:00 +0800
> Superseded by: v2
> Archive mode: file

## Change Summary

保留 v1 的批准范围和证据。用户确认 #169 先交付已实测部分，A1、A2 和 A5 中完整的原生验收移交 TF-20261211-9b4151。

## Archived Materials
- prd.md
- spec.md
- plan.md

## Restore
Read the archived v1 core docs from a new temporary restore root. Do not overwrite the current task root.

## Inheritance Baseline

- prd.md:5 | ## Goal
- prd.md:19 | ## Requirements
- prd.md:21 | 1. 项目可以按需登记一次 Action，保留已有环境和操作。同一操作供后续任务复用。
- prd.md:22 | 2. Agent 为当前聊天准备具体的 Git 仓库、TaskFlow 子项目、待建分支、所选基线及会话关联。点击 Action 前终端不执行工作树创建。
- prd.md:23 | 3. Action 优先匹配可取得的当前聊天 ID。无法区分多个请求时，列出分支和基线并等待用户选择。能够取得聊天 ID、但没有对应请求时提示回原聊天准备。
- prd.md:24 | 4. 由既有 `task-workspace start` 检查基线并直接落在项目 `.worktrees`，随后原聊天验证工作树、关联现有 checkout 并继续规划。新任务计划文档始终在工作树验证后写入。
- prd.md:25 | 5. 基线变化、检查失败或进程中断时保留请求和原因。下一次重验后再试，已创建的只核验和接续，现有分支有冲突时保留原状。
- prd.md:27 | ## Acceptance Criteria
- prd.md:29 | - A1. 已有本地环境的项目登记 Action 后，原配置和其他 Action 仍可用。下一项任务使用同一 Action，无须改动其命令。
- prd.md:30 | - A2. 请求准备结束时 Git 分支和工作树列表未改变。真实 Codex 点击后，以 Git 登记为准，工作树和分支首次出现于项目 `.worktrees`，原聊天可通过核验继续。
- prd.md:31 | - A3. 两个聊天准备不同分支时分别命中各自的请求。缺少会话 ID 时展示选择，已知会话 ID 缺少对应请求时不会消费另一条。
- prd.md:32 | - A4. 基线落后或不可访问时，分支未创建且请求仍可重试。中断后若工作树已有可信登记，二次点击返回同一个 checkout。双击或并发点击至多建立一次目标。
- prd.md:33 | - A5. Codex Action 入口和现有启动流程纳入 CI。验证 Codex 的真实桌面点击，并记录已支持五个 Agent 的入口和宿主差异。
- prd.md:43 | ## In Scope
- prd.md:45 | - TaskFlow 插件的 Action 接入、请求准备与核验、操作说明及回归测试。由用户决定是否对项目启用。
- prd.md:47 | ## Out of Scope
- prd.md:49 | - Codex 宿主策略、临时工作树迁移、全局工作树根目录、远程自动点击、发布和现有项目历史迁移。
- prd.md:51 | ## Risks / Deferred Items
- prd.md:53 | - 真机需要用户启动那次操作。终端接受的平台命令、当前聊天 ID 是否可用，以及附加工作树后的工具工作目录都需采集实际证据。
- spec.md:4 | ## Objective and Success Criteria
- spec.md:8 | ## Architecture Boundaries and Responsibilities
- spec.md:10 | - TaskFlow 项目工作区入口负责准备请求并验证返回的 checkout。通过既有项目解析区分仓库和 TaskFlow 子项目。
- spec.md:11 | - Codex 原生本地环境界面负责持久保存 Action，集成终端负责用户触发。Action 命令作为参数调用 TaskFlow，数据文件始终按字段读取，不执行文件内容或拼接 shell。
- spec.md:12 | - `task-workspace start` 负责基线、复用和创建。工作树账本继续绑定原聊天 ID，关联现有 checkout 使用当前 Codex 的附件能力，Agent 后续命令使用已核验的目录。
- spec.md:14 | ## Project Structure / Affected Files
- spec.md:16 | - `hooks/task-workspace` 及必要的同级入口、`hooks/smoke-test` 和该入口的回归测试。
- spec.md:17 | - `skills/taskflow/SKILL.md`、`skills/taskflow/references/runtime.md` 和 `hooks/README.md` 记录安装、触发、接续及失败恢复。
- spec.md:18 | - 配置与请求为项目本地操作。保留其他 Codex Action，插件无需更改用户全局环境。
- spec.md:20 | ## Interfaces, Data Flow, and Contracts
- spec.md:22 | - **准备**：输入当前仓库中的已声明项目、会话 ID、经过 Git 校验的分支及基线名称。按仓库和会话登记本机请求。请求写在项目已有忽略的工作树控制目录，不修改工作树或分支，不从请求读取可执行命令。忽略规则或目录安全无法确认时明确停止。
- spec.md:23 | - **登记**：TaskFlow 提供供项目原生界面保存的命令。命令定位受信任的 TaskFlow 安装，避免每个任务改 Action。验证 Windows Git Bash 与 Unix Bash；验证升级后入口选择或明确诊断固定安装失效。以本机实测的原生 UI 保存结果为准，不直接重写现有 TOML。
- spec.md:24 | - **触发**：用户点击。若终端有原聊天 ID，精确匹配。若没有且多个候选，先列分支与基线，按显式选择执行。先取得请求锁，再运行现有入口；共享基线仍在动作时核验。
- spec.md:25 | - **接续**：原聊天使用同一 ID 查询。只接受同仓库、同项目、同分支、同工作树身份且具有 TaskFlow 核验记录的结果。核验通过后关联 checkout，并使用其实际目录继续。附件本身不作为工作目录或占用的凭证。
- spec.md:29 | ## Invariants and Compatibility
- spec.md:31 | - 工作树只通过 TaskFlow 的既有直接创建／复用流程准备，不创建临时托管副本。基线可为非 `main`。
- spec.md:32 | - 请求按会话隔离，记录只在本地，单次触发持锁；重复成功已有结果可核验重读。
- spec.md:33 | - 不扩展 Codex 权限，不自动触发 Action。不改变已支持的五个 Agent 的普通 `task-workspace start` 路径，无需新增解释器依赖。
- spec.md:35 | ## Validation and Error Semantics
- spec.md:37 | - 请求缺失、会话无匹配、选择非法、仓库身份变化及已有分支冲突均在运行前报出。失败和中断保留请求，退出输出足够定位原因且不含秘密。
- spec.md:38 | - 第二次点击先核验完整 Git 与 TaskFlow 记录。存在可验证的 checkout 则复用该结果。只存在部分产物或身份证据冲突时，停止并保留原样，由原聊天检查恢复。
- spec.md:40 | ## Code and Test Constraints
- spec.md:42 | - 接入真实宿主前，先在本仓库回归用例覆盖选择、并发、重试、错误返回和既有入口。为真实 Windows Codex Action 留存点击前后 Git 登记和原聊天关联的证据。
- spec.md:43 | - 产品能力做在 TaskFlow 插件。Codex 原生 UI 的可用性作为集成验收单独核验。CI 不具备真实界面时以受控入口测试补充，实际桌面结果仍单列。
- spec.md:45 | ## Design Decisions and Alternatives
- spec.md:47 | - 用户确认按项目安装一次、按会话优先匹配、无法区分时由用户选择、失败保留并重验。采用原生 UI 登记保留已有配置，避免依赖未承诺的外部覆盖和刷新行为。
- plan.md:67 | ### Step 1 — 请求和接续闭环 [done]
- plan.md:73 |   - [x] 先用回归场景证明请求误选、并发和中断重进需要明确处理。
- plan.md:74 |   - [x] 实现准备、选择、执行与回执核验，统一使用原聊天占用 ID。
- plan.md:75 | - Acceptance: 真实或受控 Git 证据表明准备不建分支，失败留单，重复执行不多建 checkout。
- plan.md:80 | ### Step 2 — 项目 Action 一次登记 [in_progress]
- plan.md:86 |   - [x] 提供用于原生 Action 的稳定命令及 Windows 和 Unix 说明。
- plan.md:87 |   - [ ] 确认配置、重新打开原聊天和默认 shell 行为，并记录支持边界。
- plan.md:88 | - Acceptance: 同一 Action 能处理两个先后准备的任务；原操作和环境条目保留。
- plan.md:93 | ### Step 3 — Codex 原聊天与五宿主验收 [in_progress]
- plan.md:99 |   - [x] 将专项入口与真实 Git 接续用例接入 Bash smoke 和 Windows smoke。
- plan.md:100 |   - [ ] 在 Windows Codex 记录原聊天、点击前后 Git 登记、TaskFlow 占用和现有工作树附件。
- plan.md:101 |   - [x] 按五宿主规则记录现有入口与专属 UI 能力边界。
- plan.md:102 | - Acceptance: 符合 A2 和 A5，原聊天工具在核实过的目录继续，验收证据区分模拟和真实宿主。
