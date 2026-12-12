# Spec — 版本回退点检查不漏掉子模块改动

> Task version: v1

## Objective and Success Criteria

把 Git 中会被 ignore=all 隐藏的子模块改动纳入版本回退点检查。主仓实际记录子模块新提交后允许通过。

## Interfaces, Data Flow, and Contracts

保持 CLI 参数、基线存储位置、祖先验证和任务文件排除规则。执行仓库状态读取时显式使用 --ignore-submodules=none，覆盖 Git 自带的子模块忽略配置，同时保留子模块自身对已忽略文件的正常判断。

## Failure Modes and Rollback

- 无论本地或仓库配置是否忽略子模块，回退点检查要识别未提交的跟踪修改、未跟踪文件和主仓未记录的子模块提交。
- 子模块干净且主仓已提交其引用时放行。继续按既有规则排除任务自己的规划文件及 Todo。
- 验证从声明的子项目目录调用时，仍能发现仓库其余位置的子模块改动。

## Validation

同一夹具能区分干净、已改跟踪文件、未跟踪文件、子模块提交但主仓未提交引用和整条 Git 记录已提交五种场景。
