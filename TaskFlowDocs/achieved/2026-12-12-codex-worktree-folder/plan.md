# Plan — Codex 工作树入口与 Action 兜底目录

> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md#Interfaces, Data Flow, and Contracts`、`spec.md#Invariants and Compatibility`。

## Reference Pointers

- `hooks/start-worktree` 和 `hooks/codex-worktree-action` 的路径处理。
- 真实聊天创建流程及本地忽略验证见 `prd.md#Background / Confirmed Facts`。

## Related Tasks

- TF-20261211-d8473c 交付了 Codex Action 请求、运行和原聊天回读。
- TF-20261211-9b4151 保留 Windows 原生菜单端到端验收。当前任务修复两条入口的优先关系和目录一致性。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: root cause investigation；outcome: succeeded；incorporated: 依据两条调用路径和忽略探针区分入口误导、目录固定和宿主权限。
- [Spec] Declared `agent-skills:api-and-interface-design` — purpose: 定义请求字段及边界；outcome: succeeded；incorporated: 将目录选择绑定到准备请求，保持执行和回读一致。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 分解有依赖的运行和文档修改；outcome: succeeded；incorporated: 先隔离路径回归，再完善指引并复核宿主。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 设计先失败的集成回归；outcome: succeeded；incorporated: 比较三种目录，验证环境变化与重复点击均沿用已保存的目标。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 把用户看到的入口问题和脚本内的目标目录问题写成两项独立要求。
- [Spec] `agent-skills:api-and-interface-design` | spec.md#Interfaces, Data Flow, and Contracts | 明确准备时保存的父目录是运行与回读的共同输入，并隔离用于发现请求的本地目录。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Keep one directory choice across both paths | 将共享解析和格式变更收束到保留相同目录的一个可检验步骤。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — Verify all supported host entry paths | 先验证现有夹具复现目录错误，再用真实 Git 注册和不同环境变量验证修复。

## Preconditions

- 已核实 `origin/main` 与准备工作树的 `main` 都在 `2a88bdc`。开发签出及分支已附加当前聊天。
- 目标是插件规则层。用户已确认目录在准备时锁定，存储使用项目内忽略目录，旧请求重新准备。
- 取得 v1 计划批准后实施。

## Plan Review

- Verdict: sound
- Coverage: 直接优先、授权边界、请求保存和回读、默认和自定义目录、旧请求及五宿主在步骤中有对应检查。
- Verifiability: 使用明确 Git 路径和记录断言，区分实际 shell 执行和宿主 UI 验收。
- Layer ownership: 宿主审批权限，TaskFlow 解析目录和管理工作树，Action 仅负责用户触发及回读。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-12 13:57 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: ceed32e115f2a763f5b48653f252905ec77e2b83

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 核对共享 TaskFlow start 对默认与单数目录的保留行为及 Claude Code 入口。
- host-coverage/codex: Step 3 | 用 Windows 启动器与真实 Git 集成夹具验证直接入口和 Action 的目录一致性，登记原生 UI 验收边界。
- host-coverage/codebuddy: Step 3 | 核对宿主使用共用 start，检查它仍遵守目录选择、基线及工作树记录。
- host-coverage/dsh: Step 3 | 用共用入口及宿主一致性夹具核对 dsh 的入口和阶段状态。
- host-coverage/trae: Step 3 | 核对 Trae 的共用入口和预检说明，运行同一套目录合同用例。

## Steps

### Step 1 — Keep one directory choice across both paths

- Goal: 准备时解析工作树父目录，运行和核验读取同一个请求字段。
- Dependencies: v1 计划批准。
- Implementation checklist:
  - [x] 先加入只支持单数目录、显式目录跨终端和旧请求的失败用例。
  - [x] 复用共享目录选择逻辑，Action 保存已验证的目录并用于创建、检查冲突及结果核验。
  - [x] 按已确认的方案存放本地请求，拒绝不安全路径，旧请求提示原聊天重新准备。
- Acceptance: 直接与 Action 在同一输入下选择相同父目录，运行环境变化时请求仍保留原目标。
- Verification: 用真实 Git 验证三种目录、重复执行、忽略结果，以及旧请求和已有工作树保留。
- Rollback: 回退请求和共享目录代码的提交，并保留已有工作树。
- Status: done

### Step 2 — Prefer the direct Codex entry

- Goal: 将直接调用、宿主审批、用户触发兜底写入主技能及运行参考。
- Dependencies: Step 1 的最终接口。
- Implementation checklist:
  - [x] 在 Agent 入口和桌面宿主说明中标明直接流程及有条件的 Action 兜底。
  - [x] 说明请求存储、重新准备和原聊天接续。
- Acceptance: 读者能在原聊天选择正确入口，并区分权限审批、基线失败和目录冲突。
- Verification: 核对文档与实际命令输出；保持现有菜单和集成终端说明。
- Rollback: 回退指引修改。
- Status: done

### Step 3 — Verify all supported host entry paths

- Goal: 核对新的 Action 行为和共用路径对五个宿主的影响。
- Dependencies: Step 1、Step 2。
- Implementation checklist:
  - [x] 执行定向 Action、共用工作树和宿主回归。
  - [x] 记录各宿主结果、实际环境和既有原生菜单验收的边界。
- Acceptance: 默认路径和项目指定路径均可复用或新建；失败时保留已准备请求与现有工作树。
- Verification: Bash 集成用例和 Windows 启动器跑真实 Git；静态核对其它宿主入口与既有回归。
- Rollback: 回退夹具更新。
- Status: done

## Checkpoints

- v1 Git 提交覆盖共享入口、Action、回归、说明及任务证据。

## Verification / Review

- 定向测试通过。Windows 启动器和真实 Git 集成验证了默认、单数及显式目录，另核对旧请求和既有工作树保留、目录重定向拒绝及工作树环境的忽略规则。
- `hooks/test-host-parity`、`hooks/test-project-scope`、相关 Bash 语法检查和 `git diff --check` 已通过。
- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

## PR Preparation

- 按仓库 PR 模板填写。Summary 对应目录选择与 Codex Action 兜底，TaskFlow traceability 对应本任务、文件范围及已核实的 hkwuks/TaskFlow main（2a88bdc）。
- Verification 对应本 Plan 的结果、通过的 Skill 校验和 diff 检查。[Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/48941707270) 通过。验证提交为 f5f6659，Ubuntu、macOS 和 Windows 冒烟测试、场景评估与 Todo 合并检查均通过。用户要求 CI 通过后合并，原生菜单整链验收继续由 TF-20261211-9b4151 跟踪。
- Review boundaries 核对密钥、无关文件、远端和基线，并标明原生菜单验收仍由 TF-20261211-9b4151 跟踪。

## Change Log

- v1 实现直接入口指引与 Action 请求目录绑定，记录 Windows Git 集成和五宿主的共享入口验证。
- 用户复核后，明确直接创建以当前聊天允许的目标路径为前提，命令审批仍受宿主路径规则约束，Action 仅用于宿主允许的用户触发场景。

## Follow-ups

- TF-20261211-9b4151 按现有范围继续原生菜单实测。

## Version History

- v1 — planning.
