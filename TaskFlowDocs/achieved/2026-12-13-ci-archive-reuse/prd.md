# PRD — 归档待办条目时复用已通过的 CI

> Task version: v1
> Status: completed

## Goal

归档将任务文档移入 `achieved`、收束待办字段时，复用同一 PR 已成功的重型检查，避免一轮约 16–19 分钟的 Windows 重跑。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

本地回放了 #171 的 `2ea88b5..b690d26` 和 #172 的 `f5f6659..2b93134`。两者均只因 `TaskFlowDocs/todo.md` 被 `docs_only` 拒绝，移除该路径后通过。Todo 中的 `## Item template` 被 Smoke 读取，所以不能豁免整个文件。

## Requirements

- 只允许有实际文档归档的待办收束。保持同一条目的标题、ID、Goal 和原任务目录名，状态变为 `done`，链接转到同名 `achieved` 目录。
- 待办模板、说明、其他条目或顺序有改动，文件不可读取或内容不明确时继续正常跑 CI。
- 保留同 PR、同 base、先前成功结果、作业身份与祖先关系等边界。Todo 合并审计继续独立运行。

## Acceptance Criteria

- 能接受已有两条真实归档差异，模板修改、普通 Todo 编辑、单方面改状态、归档路径错配和源码变动全部退回正常检查。

## External Facts
- Depends on external facts: no
- Why not: 事实和验收以 `tools/ci-reuse.py`、`tools/workflow-affected` 和本地 Git 里可复读的 #171、#172 提交。 为准。

## In Scope

修改 `tools/ci-reuse.py` 和已有回归 `tools/test-ci-reuse.py`。回放真实历史的 Git 差异，不向 GitHub 创建试验 PR。

## Out of Scope

本轮不改变 main 运行全量检查的规则，不变更发布时间或发行标签。

## Risks / Deferred Items

沿既有 Todo 保留后续在实际合入代码后的首次符合条件 PR 核对机会，当前验收采用用户确认的本地回放。

## Open Questions

用户已确认行为边界和本地验收方法。
