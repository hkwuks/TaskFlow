# Spec — 为合并提交验证实际测试树
> Task version: v1

## Interfaces, Data Flow, and Contracts

- CI 在 checkout 后、执行来自 PR 的脚本前记录实际的 `HEAD^{tree}`，并沿用已有的同仓 PR 凭据 artifact。
- main 的复用路径从可信 artifact 读取树，和 main 的精确文件树比较；不因 PR 改动判定脚本而直接否决已成功的精确树作业。继续校验工作流、仓库、PR/基线/运行身份和作业完成状态。
- 只对已成功的现有作业组输出复用结果；记录不足正常运行。现有其他复用路径保持原有边界。

## Invariants and Compatibility

不为旧的无树记录新增回退通道，不为 fork 或不同 workflow 放宽信任。发布提交走独立流程。

## Code and Test Constraints

先加失败用例再修改实现。覆盖完全同树与脚本变更、不同树、无证据、workflow 变化、失败或 skipped 的 job；运行现有 CI 复用测试。
