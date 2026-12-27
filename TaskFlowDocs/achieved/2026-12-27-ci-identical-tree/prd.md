# PRD — 主分支复用同一 Git 树的 PR CI
> Task version: v1
> Status: completed

## Goal

让实际测试文件与合并后的文件完全相同时，不再重复运行已通过的 CI。

## Task Kind

- Kind: defect

## Problem

PR #187 的 macOS 冒烟通过，实际检出的 `feb9035` 和合并提交 `0ed52e8` 的 Git 树都是 `10cedbd189f67cb962317471fc2d68f488bf14ad`。合并后仍重新排队，因为复用检查拒绝依据改过 `tools/ci-reuse.py` 的 PR：目前它既判定复用，又生成凭据。

## Requirements

- 对经 GitHub 关联的同仓合并，只有可信记录表明实际测试的文件树与 main 相同，且对应作业已完成并成功时，才允许复用。
- 工作流或证据不可验证、树不同、作业没有实际成功时，重复运行检查。
- 保留既有的 PR 文档跟进和发版元数据复用边界；本任务不改已经准备的 v1.3.16，也不改变发版批准流程。

## Acceptance Criteria

- 复现 #187 类型的变更：判定脚本改变但可信记录工作流未变，且已测树与合并树一致时可复用。
- 树不同、元数据缺失、工作流变化、作业失败或跳过时不可复用。
- 不自动把“PR 绿”或“相同分支”当成测试证据。

## External Facts

- Depends on external facts: yes
- Source: https://github.com/hkwuks/TaskFlow/actions/runs/52079552510/job/161032902769
- What it settled: PR 的 macOS 作业实际跑完；检出的提交和主分支合并提交的文件树相同。
