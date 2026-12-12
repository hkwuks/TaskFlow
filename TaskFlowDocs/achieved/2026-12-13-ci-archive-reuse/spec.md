# Spec — 归档待办条目时复用已通过的 CI

> Task version: v1

## Objective and Success Criteria

归档将任务文档移入 `achieved`、收束待办字段时，复用同一 PR 已成功的重型检查，避免一轮约 16–19 分钟的 Windows 重跑。

## Interfaces, Data Flow, and Contracts

以已通过代码提交及当前头提交作为输入。现有纯任务 Markdown 路线继续工作。出现 Todo 路径时对比两个提交中的原始内容，确保未归档的区段逐字保留；每条有变化的记录由原 active Plan/PRD 与同名归档 Plan/PRD 的路径变化配对，并核对归档状态、标题、ID、Goal 和被缩减的字段。不确定时沿用既有完整运行。

## Invariants and Compatibility

- 只允许有实际文档归档的待办收束。保持同一条目的标题、ID、Goal 和原任务目录名，状态变为 `done`，链接转到同名 `achieved` 目录。
- 待办模板、说明、其他条目或顺序有改动，文件不可读取或内容不明确时继续正常跑 CI。
- 保留同 PR、同 base、先前成功结果、作业身份与祖先关系等边界。Todo 合并审计继续独立运行。

## Failure Modes and Rollback

不能证明输入满足契约时退出失败，或由现有安全回退继续。只回退本任务的脚本和回归测试。

## Validation

能接受已有两条真实归档差异，模板修改、普通 Todo 编辑、单方面改状态、归档路径错配和源码变动全部退回正常检查。
