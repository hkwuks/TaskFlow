# Spec — 自动更新并校验双语固定版本安装示例

> Task version: v1

## Objective and Success Criteria

后续发版只输入一次版本，既有中英文固定版本安装命令自动更新，漏改或误改可以在发布前发现。

## Interfaces, Data Flow, and Contracts

保留两个命令的参数与退出约定。以命令形状提取标签和检出目录，按语义只改版本字段；在 release-version 原有暂存校验之后才替换目标。发布检查用同一规则校验双语的每个必需命令，包括 clone 行上的标签和目录两处。既有 Version 及 marketplace 检查仍执行。

## Invariants and Compatibility

- 按现有公开安装命令的形状识别 Claude Code 标签、Codex `--ref`、Git 检出标签及目录名、CodeBuddy 本地目录和 dsh 本地路径；Trae 使用同一检出。
- `release-version` 与 `release-check` 共享这一识别规则。两个 README 分别核对，旧、缺失或格式错误的固定版本示例不能通过。
- 普通未固定版本的说明及历史内容维持原样，不增加运行时依赖，不改已发布标签。

## Failure Modes and Rollback

不能证明输入满足契约时退出失败，或由现有安全回退继续。只回退本任务的脚本和回归测试。

## Validation

真实双语示例的所有安装引用随测试版同步。将任一语言的 Codex ref、clone 目标或宿主本地路径改旧，或删掉应有的固定版本命令，检查失败。
