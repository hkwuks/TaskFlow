# Plan — 已归档工作树的安全复用与快照恢复
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md` 的架构职责、接口、验证和 Git 状态不变量。

## Reference Pointers

- `reference/verification.md` 记录真实只读核对和五宿主实测配置入口。
- `TaskFlowDocs/repository-docs/index.md` 指向贡献规范及代码约定。
- `skills/taskflow/references/runtime.md` 给出五宿主的共享模式、命令和挂钩入口。
- `hooks/test-reuse-worktree` 包含现有 Windows 可运行的 Git 夹具及故障注入。

## Related Tasks

- `TF-20261202-a2ffc4` 的归档任务修复单纯路径移动后的释放。这次处理本地分支清理、归档归属、快照和失败恢复。
- `TF-20261201-643914` 定义了逐会话领取、释放和人工核实。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 用于将四个现象定位到候选归属、实际交接和恢复断点。
- [Spec] Declared `agent-skills:spec-driven-development` — 用于明确归档证明、新任务基线和恢复快照的职责与校验。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 用于按照依赖顺序分成三个可独立验收的步骤。
- [Test] Declared `agent-skills:test-driven-development` — 用于先复现失败，再验证 Git 提交、数据与释放状态。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Acceptance Criteria | 指定被错误接受的任务 A 为反例，并要求拒绝前后 Git 和证据不变。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 把历史归属与新任务起点分开核实，约束原分支重建和回滚。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 先交付共同归属校验，再连接清理和恢复，最后回归已发布入口。
- [Test] `agent-skills:test-driven-development` | plan.md#Test Design | 用夹具比较确切 Git 管理目录、证据字节、快照分支与所有权状态。

## Preconditions

- [x] 目标为 `hkwuks/TaskFlow` 的 `main`。新分支建立前远端和本地均为 `dc1e0cfe39cb69f326d5647edef9d233c17df952`。
- [x] 任务隔离在 `.worktrees/2026-12-03-archive-worktree-handoff` 的 `fix/2026-12-03-archive-worktree-handoff` 分支。
- [x] 按 `TaskFlowDocs/repository-docs/index.md` 读取 `README.md`、`CONTRIBUTING.md`、`CODE_STYLE.md` 和运行时宿主矩阵。此克隆无本地 `personal.md`。插件行为属贡献规范中的第一行，项目内命令指引随同它使用同一入口。
- [x] 已确认补认旧 detached 的证据门槛、显式受管理切换及旧快照原分支重建。
- [x] 用户已批准 v1。已核对 PR 模板和 GitHub 目标，字段映射见下。

## Pull request checklist mapping

- 模板：`.github/pull_request_template.md`。标题和 Summary 概述已归档工作树复用、分支清理及快照恢复。
- TaskFlow traceability：`TF-20261203-cd3970` 和当前任务目录；范围为归档归属、可信释放、交接恢复、共享入口和相应回归。
- Base branch / Target repository：`hkwuks/TaskFlow` 的 `main`。2026-12-03 提前核对当前远端和本地远端跟踪分支均为 `dc1e0cfe39cb69f326d5647edef9d233c17df952`。GitHub 返回同名目标仓库且默认分支为 `main`，同名 head 没有开放的 PR。
- Verification：对 `origin/main...HEAD` 的 `git diff --check` 通过；本地工作树回归、五宿主配置入口夹具和 Skill 校验见 Verification / Review。Hooks CI 由 draft PR 触发，结果在拿到运行记录后更新。
- Review boundaries：变更仅涉及修复和本任务记录；基线与目标已核实；PR 正文记录真实宿主交互和跨平台 CI 的验证范围。正文只包含可公开的归档拓扑与夹具结果。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 审查 `hooks/hooks.json` 的命令入口和统一 Skill，由隔离仓库实跑共享命令，并注明宿主验证等级。
- host-coverage/codex: Step 3 | 核对 `.codex-plugin/plugin.json`、`hooks/hooks-codex.json` 和 Windows 命令，通过当前 Codex 会话运行共享命令并记录实际结果。
- host-coverage/codebuddy: Step 3 | 核对 `.codebuddy-plugin/plugin.json`、`hooks/hooks-codebuddy.json` 与共享命令，运行可用的宿主夹具并注明证据来源。
- host-coverage/dsh: Step 3 | 核对 `dsh/index.js`、`hooks/hooks-dsh.json` 以及共享命令路径，跑既有 dsh 事件夹具并注明证据来源。
- host-coverage/trae: Step 3 | 核对安装引用和 `hooks/hooks-trae.json` 到共享命令的入口，以可用宿主夹具和共同命令验证，注明证据来源。

## Plan Review

- Verdict: sound
- Coverage: A1 对应 Step 1，A2 对应 Step 1 和 2，A3/A4 对应 Step 2，A5 对应 Step 3。
- Verifiability: 检查已归属的归档和证据字节，而非只检查退出码。检查新 HEAD 等于核实的基线、实际复用同一个 Git 管理目录以及快照恢复后确实可查到旧提交。
- Layer ownership: 在归档和 Git 占用层修复事实，在各入口共用其验证。测试固定实际前置条件，日志和手工确认仅用于真实不确定状态。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-03 14:31 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: ab1f195d065b9e60315607a66628d9e5f1d11d7e

## Steps

先证明归档属于哪棵工作树，再用这份证明保障清理和恢复，最后核对五宿主实际使用的入口。

### Step 1 — 统一归档归属与候选校验

- Goal: 防止扫描从基线猜测任务和命令把旧证据存进错误快照。
- Dependencies: 使用用户已确认的归属和历史记录边界。
- Files: `hooks/archive`、`hooks/worktree-owner`、`hooks/start-worktree`、`hooks/reuse-worktree`、`hooks/repository-check`、相关 Git 夹具。
- Implementation checklist:
  - [x] 先写串任务及逾越基线两条最小回归。
  - [x] 建立归档到工作树的可核实关联，让三个入口共用，并在交接锁内重验。
- Acceptance: 仓库包含多个归档时仍能判定实际归属。不同归属及含糊旧记录不会启动交接。
- Verification: 在夹具中添加 A 后让 B 成为实际归档。比较候选输出、拒绝前后 HEAD、证据和值班状态。保留既有正常分支交接断言。
- Rollback: 回退本步代码和测试，保留源工作树与归档证据。
- Status: done

### Step 2 — 连接分支清理、快照保护和失败恢复

- Goal: 受管理切换能保住释放记录，本地旧提交得到 Git 可达性保护。
- Dependencies: Step 1 的归属校验可用。清理与恢复边界已由用户确认。
- Files: `hooks/reuse-worktree`、`hooks/worktree-owner`、`hooks/test-reuse-worktree`、`hooks/test-worktree-ownership`。
- Implementation checklist:
  - [x] 按确认方案实现安全切换和本地存档保护，测试已合并、仅本地归档和多会话场景。
  - [x] 让恢复路径核对快照原分支与提交。验证同名冲突、路径和忽略文件安全。
  - [x] 回滚时仅在记录和现场均匹配的情况下恢复原可信释放。
- Acceptance: 清理后能复用同一 Git 工作树，历史本地归档和快照仍可访问。恢复不会接管有持有者的工作树。
- Verification: 分别测试已合入并删分支、独立本地归档、新基线推进、同名目标冲突和注入中断。检查每个状态的完整 Git 对象、目录及会话记录。
- Rollback: 沿现有交接日志恢复原路径、分支/HEAD、证据和释放状态，保留已创建的本地归档引用。
- Status: done

### Step 3 — 验证宿主入口并更新用法

- Goal: 五个 Agent 可使用同一交接路径，诊断会说明无法复用的原因。
- Dependencies: Step 1 和 2 完成。
- Files: `skills/taskflow/SKILL.md`、`skills/taskflow/references/runtime.md`、`hooks/README.md`、适用的贡献规范和既有 smoke 测试。
- Implementation checklist:
  - [x] 记录归档、释放、清理、复用和恢复的调用顺序。
  - [x] 验证五宿主入口、运行可用的事件夹具，分别记录限制。新回归纳入既有 smoke 路径。
  - [x] 按贡献规范执行适用本地检查，记录尚需 CI 的项。
- Acceptance: 五行宿主检查都有可追溯证据，流程文档和命令一致。
- Verification: `hooks/test-reuse-worktree`、`hooks/test-worktree-ownership`、宿主配置检查、适用的宿主夹具、Skill 定义检查和 `git diff --check`。
- Rollback: 回退对应指引及接入变更，通过保留的 Git 引用和交接日志继续访问旧任务。
- Status: done

## Test Design

- A 和 B 都已归档时，证明误选 A 不改 B 的现场，也不创建错误快照。
- 同一 Git 工作树从归档提交切换后，使用管理目录路径和精确提交检查是否实际复用。
- 快照恢复前后比较旧分支、证据值、忽略文件和引用。用已有故障夹具注入切换失败并检查可信与未知两类结果。
- 以两个会话分别持有、释放及仍有持有者的场景核对原有多会话限制。

## Checkpoints

- 计划批准后开启回归；先证实原缺陷，再在修复分支记录结果。
- 每步完成时将实测命令和结果写入当前计划。暂停前提交需保留的工作并释放本会话。

## Verification / Review

- 2026-12-03 Step 3: 五个已发布配置入口夹具、宿主 parity 和 Skill 校验通过。

- 2026-12-03 Step 2: 受管理清理及本地归档可复用，快照重建和保守回滚均通过。

- 2026-12-03 Step 1: 错归属拒绝，诊断和自动交接识别已核实的工作树归档。

- `hooks/test-reuse-worktree` 在 Windows Git Bash 通过。覆盖归档 B 拒绝 A、原分支删除后的快照重建、同名不同提交拒绝、恢复时保留占用、受管理停放和清理、仅本地归档的复用，以及 reflog 过期后的正式归档复用。修复前增加的串任务测试能触发明确失败。
- `hooks/test-worktree-ownership`、`hooks/test-worktree-candidates`、`hooks/test-ledger-lock`、`hooks/test-task-integrity` 和 `hooks/test-write-entry` 均通过。宿主 parity 夹具、Skill 定义和 Bash 语法检查通过。
- 真实基金估值工作树仅做只读检查，确认归档关联和可信释放。没有在该仓库执行交接。其本地 `main` 有未提交改动，并与本地记录的 `origin/main` 分叉。
- 重跑的 Ubuntu smoke 通过。macOS 夹具报出归档诊断将实际归档识别为未知。本机复现了调用者字段分隔符为空时旧归档解析失败，为解析器显式指定分隔符并加入对应回归。若诊断仍失败，夹具输出合成工作树的解析路径供定位。
- 后续 macOS Hooks 运行记录了确切根因：系统 awk 将路径正则字符类里的斜杠解释为正则结束符。归档索引改用斜杠字段划分，只接受 TaskFlowDocs、achieved、任务名和 plan.md 四个字段，仍要求引入提交出现在所属工作树记录中。
- GitHub Hooks CI 已通过。代码提交 e7cab33 的 Ubuntu、macOS、Windows smoke 及其余已执行检查均成功。正式 CI 结果见 [Hooks run 47056819155](https://github.com/hkwuks/TaskFlow/actions/runs/47056819155)。
- host-coverage/claude-code: verified | reference/verification.md
- host-coverage/codex: verified | reference/verification.md
- host-coverage/codebuddy: verified | reference/verification.md
- host-coverage/dsh: verified | reference/verification.md
- host-coverage/trae: verified | reference/verification.md
- 五宿主结果来自各配置入口及 Git 工作树夹具，单独标明宿主真实交互覆盖。
- PR #165 的首轮 Hooks CI 在 Ubuntu 报告归档清理提示缺少远端基线说明，在 macOS 提前退出工作树复用夹具。已恢复基线说明、核对受管理切换入口，并简化历史归属处理中 Bash 与 awk 的数据传递；为工作树夹具增加失败位置和未合入分支保护断言。Windows Git Bash 重跑归档章节及工作树夹具前段通过，覆盖归属诊断、未合入分支拒绝和失败回滚。

## Change Log

- 2026-12-03 v1 草案，录入工作树归档交接缺陷、现有复现和验证安排。
- 2026-12-03 v1 工作修订，依据用户确认落实旧记录补认、清理时点与原分支重建的三项边界。
- 2026-12-03 v1 工作修订，归档增加本地归属记录，自动和手动复用共用归属校验，清理和恢复使用可核实的 Git 引用和占用状态。

- 2026-12-03 v1 工作修订，记录草稿 PR 的模板字段与远端核对。

- 2026-12-03 v1 工作修订，修复 PR #165 的 smoke 回归并增强失败诊断。

## Follow-ups

- 修复后的正式 PR、CI、验收归档与发布按独立授权执行。

## Version History

- v1 — planning.
