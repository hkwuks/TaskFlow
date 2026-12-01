# 保护规划草稿并核对任务目录

> Task version: v1
> Status: completed

## Task Kind

- Kind: defect

## 目标与验收

- 初始文件清单和内容均匹配时才允许撤销。增删文件、修改正文、额外目录或缺少初始凭据时保留任务及登记。
- 根目录存在带 TaskFlow 标记的任务文档或 Todo 指向缺失任务目录时，报告路径并返回 needs-user-input。普通项目同名文件可正常使用。
- 工作区只有未跟踪文件时，显示有改动，保留原有退出码。

## External Facts

- Depends on external facts: no
- Why not: 需求来自`hooks/task` 和 `hooks/repository-check` 的本地命令复现及用户对行为的确认。
