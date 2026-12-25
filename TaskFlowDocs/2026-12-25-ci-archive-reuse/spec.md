# Spec — Correct trusted CI reuse for archived task follow-up commits
> Task version: v1

## Objective and Success Criteria

## Architecture Boundaries and Responsibilities

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

- 在已有 `reusable_followup` 验证中识别 promoted 与 in_progress 的正式归档，校验 Todo 及任务文件迁移。
- 前一轮 classifier 有变更时仍核对可信 workflow 和复用实现、原始元数据、完整作业列表和每项实际成功，不复用缺失或跳过作业。
- `reuse-worktree` 成功时输出明确的 old/new 路径；`taskflow` 指引 Agent 在聊天中逐一说明。

## Invariants and Compatibility

## Validation and Error Semantics

## Code and Test Constraints

- 复现 PR #184 的真实差异，并测 Todo 的恶意或意外变化、作业缺失和不可信 workflow。
- `hooks/test-reuse-worktree` 验证自动、显式 start/resume 以及失败情况；配置和文档检查覆盖七宿主。

## Design Decisions and Alternatives

## Open Questions
