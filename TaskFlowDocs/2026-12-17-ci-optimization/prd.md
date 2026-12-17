# PRD — CI 优化
> Task version: v1
> Status: in_progress

## Goal
减少主分支重复 CI，保持检查覆盖和证据不足时全量运行。

## Task Kind
- Kind: capability

## Background / Confirmed Facts
PR 归档可复用；main 推送全量运行，Windows smoke 约 16 分钟。

## Requirements
- 纯发布提交按受影响输入分类，且必须验证已有成功基线。
- 合并后仅在可验证成功 PR 覆盖实际合并输入时复用；证据不足全量运行。
- 保留 Todo 审计；测量 Windows 耗时后评估并行，不删除测试。

## Acceptance Criteria
正反例覆盖发布、合并、代码和工作流变动、失败与缺失证据；记录 Windows 耗时及决定。

## External Facts
- Depends on external facts: no
- Why not: 当前行为和测试可由 `tools/ci-reuse.py` 与 `.github/workflows/hooks.yml` 验证。

## In Scope
主分支安全复用和 Windows 并行评估。

## Out of Scope
删除测试、降低未知情况的门槛和修改项目外文件。

## Risks / Deferred Items
合并冲突、连续推送、未知基线和工作流信任必须保守处理。

## Open Questions
无；用户已同意先复用再评估并行。