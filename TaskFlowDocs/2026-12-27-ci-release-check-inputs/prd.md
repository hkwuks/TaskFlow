# 发版检查不复用旧结果
> Task version: v1
> Status: checking

## Goal

在 CI 中实时校验发布标签和 Git 历史，不用同树替代。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

`hooks/release-check` 会读取标签、提交及历史。旧的 PR 与主分支合并复用路径可能仅凭已有作业结果跳过该检查。

## Requirements

- GitHub workflow 在路径分类选中发版检查时始终真实执行；main 保持每次选中。
- 移除复用脚本中发版检查组和输出；不改变冒烟、评估和 Todo 审计规则。

## Acceptance Criteria

成功的历史 release 作业不产生复用结果；分支选择规则不扩大；既有冒烟和评估复用测试通过。

## External Facts

- Depends on external facts: no
- Why not: 输入由本仓库的 `hooks/release-check:271` 和 `.github/workflows/hooks.yml` 定义。

## Out of Scope

不按平台拆复用，不修改已准备的发布候选，不发版。
