# 发版检查只复用同输入结果
> Task version: v2
> Status: completed

## Goal

发版检查在文件、检查脚本和实际 Git 输入一致时复用。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

`hooks/release-check` 会读取标签、提交及历史。旧的 PR 与主分支合并复用路径可能仅凭已有作业结果跳过该检查。

## Requirements

- 同仓 PR 合并后，仅当实际检出的树、workflow、Git 标签和分支输入完全匹配，且原发版检查和凭据上传都成功时，可以复用。
- 找不到可信记录、标签不同、工作流或采集脚本变更、旧 SHA 固定方案读提交历史时照常执行；不改变冒烟、评估和 Todo 审计规则。

## Acceptance Criteria

同输入返回 release 复用；树、标签、分支、检查脚本或实际执行证据不同不复用；既有冒烟和评估复用测试通过。

## External Facts

- Depends on external facts: no
- Why not: 输入由本仓库的 `hooks/release-check:271` 和 `.github/workflows/hooks.yml` 定义。

## Out of Scope

不按平台拆复用，不修改已准备的发布候选，不发版。
