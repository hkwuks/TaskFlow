# 已归档工作树的空闲识别与复用
> Task version: v1
> Status: in_progress

## Goal

让 TaskFlow 在有可信证据时直接复用已归档工作树。对仍有持有者或确实缺少可信证据的工作树，说明原因并保持安全交接。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- Digdig 的图片修复工作树已归档并合入，Git 干净且登记会话数为 0。TaskFlow 在迁移目录前后均返回 `unknown`，登记为 `trusted=no`。旧任务的 reflog 记录了交接后快进，当前证据不能确定当时的领取或释放顺序。
- 隔离 Git 仓库复现了两条会把可信释放变为未知的路径。释放后直接快进，再普通领取和释放，状态依次为 `released → stale → unknown`。仅移动工作树路径也出现同样状态。持有会话期间快进，最后释放后仍为 `released`。
- 原会话由 Agent 自行设置 `TASKFLOW_WORKTREE_DIR=.worktree`。用户没有指定该路径。本任务解决复用判断与占用释放。

## Requirements

- R1. 可信释放后仅移动路径时，Git 工作树身份、分支、HEAD 一致且无登记持有者的候选可恢复可信释放，再通过既有交接流程复用。
- R2. 受管理的 Git 更新应先为本会话领取工作树。HEAD 在释放后变化、记录缺失、历史可信状态已丢失或存在外部写入疑点时，继续拒绝自动交接。确需复用时，核实该工作树一次再走已有确认路径。
- R3. Agent 最后一次写入和提交结束，且其后台写入已经结束时，释放自己的占用。继续写入时重新领取。其余会话的占用和未归档任务的隔离继续有效。
- R4. 候选被跳过时，Agent 能区分缺少记录、缺少可信释放、工作树身份或提交已改变以及仍被持有。

## Acceptance Criteria

- A1. 真实 Git 隔离夹具对可信释放记录执行普通 `git worktree move` 后，读到 `released`。状态查询保持只读，下一项任务能通过 `task-workspace start` 复用同一 Git 工作树管理目录并领取自己。
- A2. HEAD 或分支变化、未知历史、损坏记录、锁、待恢复交接或其他持有会话均不能走自动复用；旧位置仍存在时保守判断。两个写入者分别释放，最后一个才可满足释放条件。
- A3. 已领取后快进、提交、释放可以保持可信。无可信记录的旧工作树经独立核实，可通过现有确认交接建立新的可信记录。临时停工释放后，原任务写入重新领取，未归档工作树仍不能交接给新任务。
- A4. Claude Code、Codex、CodeBuddy、dsh 和 Trae 的共享入口和差异均有验证记录，真实运行、事件夹具与文档核对分别标明。

## External Facts

- Depends on external facts: no
- Why not: `hooks/worktree-owner` 定义状态判定，`hooks/test-reuse-worktree` 用隔离 Git 仓库核对交接。Digdig 的会话和只读账本观察用于复现背景。

## In Scope

- 工作树所有权状态、候选日志、既有显式交接、Agent 领取与释放指引及其回归验证。

## Out of Scope

- Digdig 当前数据和宿主全局配置的变更。
- 以超时、单轮停止、任务阶段、Git 干净或用户未发新消息推断会话已终止。

## Risks / Deferred Items

- Git 状态读取和交接之间存在竞争。交接必须在现有锁内重验。
- 已丢失可信状态的记录保留人工核实入口，已有未释放的其他会话按会话逐一核实。

## Open Questions

- 工作树移动、历史未知与停工时机的规则均已在本会话确认。
