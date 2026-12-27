# Archived Version v1 — Plan — 发版检查不复用旧结果
> Task: 2026-12-27-ci-release-check-inputs
> Version: v1
> Status: superseded
> Archived: 2026-12-27 22:52 +0800
> Superseded by: v2
> Archive mode: file

## Change Summary
v2 用可验证的文件树、Git 标签和同名分支指纹替代 v1 一律不复用。v1 本地代码检查点为 1bea115。

## Archived Materials
- prd.md
- plan.md

## Restore
Read the archived v1 core docs from a new temporary restore root. Do not overwrite the current task root.

## Inheritance Baseline

- prd.md:5 | ## Goal
- prd.md:17 | ## Requirements
- prd.md:19 | - GitHub workflow 在路径分类选中发版检查时始终真实执行；main 保持每次选中。
- prd.md:20 | - 移除复用脚本中发版检查组和输出；不改变冒烟、评估和 Todo 审计规则。
- prd.md:22 | ## Acceptance Criteria
- prd.md:31 | ## Out of Scope
- plan.md:54 | ### Step 1 — Remove release reuse [done]
- plan.md:60 |   - [x] 回归验证成功历史作业也不能复用。
- plan.md:61 |   - [x] 删除发版检查的复用路径并执行本地 CI 校验。
- plan.md:62 | - Acceptance: 选中的发版检查每次运行。
