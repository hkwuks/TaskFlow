# Correct trusted CI reuse for archived task follow-up commits
> Task version: v1
> Status: planning

## Goal

Correct trusted CI reuse for archived task follow-up commits

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- PR #184 的功能提交通过全部三平台作业，归档提交仅变动任务文档与 Todo，却再次运行全部作业。
- 原条目为 `promoted`；复用检查只认 `in_progress`。该 PR 还改了分类器，触发独立的信任限制。
- 本会话复用前名为 `gemini-repository-install`，复用后名为 `ci-archive-reuse`；现有输出只直接显示新路径。

## Requirements

- 在验证原始及归档任务文档、Todo 唯一性和未改其他条目的前提下支持真实的 promoted 归档。
- 前一轮修改分类器时，仅在受信工作流和复用脚本未变、目标作业实际成功、同 PR 基线和前后提交关系均核实的情况下考虑复用。
- 工作树交接成功后输出复用前与复用后的名称和完整路径；失败不报告成功；Agent 在回复中告知。

## Acceptance Criteria

- #184 的真实提交回放通过；额外 Todo 编辑、缺失文档或失败/跳过作业拒绝复用。
- 自动交接与显式 start/resume 覆盖新旧路径，失败及非复用不误报。
- 保持七个已支持 Agent 的共享入口行为一致。

## External Facts

- Depends on external facts: no
- Why not: 缺陷依据 `tools/ci-reuse.py` 与 `hooks/reuse-worktree`、已取得的 PR 提交和 CI 日志，行为通过本地 Git 回放验证。

## In Scope

## Out of Scope

## Risks / Deferred Items

## Open Questions
