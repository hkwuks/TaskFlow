# PRD — 版本回退点检查不漏掉子模块改动

> Task version: v1
> Status: completed

## Goal

把 Git 中会被 ignore=all 隐藏的子模块改动纳入版本回退点检查。主仓实际记录子模块新提交后允许通过。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

真实夹具中子模块变脏，通常的 Git status 无输出，显式 --ignore-submodules=none 能查到，而 version-baseline check 返回 0。任务项目在仓库子目录时，版本回退点的检查范围仍是整个 Git 仓库。

## Requirements

- 无论本地或仓库配置是否忽略子模块，回退点检查要识别未提交的跟踪修改、未跟踪文件和主仓未记录的子模块提交。
- 子模块干净且主仓已提交其引用时放行。继续按既有规则排除任务自己的规划文件及 Todo。
- 验证从声明的子项目目录调用时，仍能发现仓库其余位置的子模块改动。

## Acceptance Criteria

同一夹具能区分干净、已改跟踪文件、未跟踪文件、子模块提交但主仓未提交引用和整条 Git 记录已提交五种场景。

## External Facts
- Depends on external facts: no
- Why not: 结论以 `hooks/version-baseline`、`hooks/test-version-baseline` 和本地 Git 夹具 为准。

## In Scope

修改 `hooks/version-baseline` 和已有 Git checkpoint 测试，必要时用现有子项目用例核对。

## Out of Scope

发布和其他两条独立修复。

## Risks / Deferred Items

使用本地 Git 和宿主事件夹具验证，实际宿主返回字段未实测的位置单独说明。
