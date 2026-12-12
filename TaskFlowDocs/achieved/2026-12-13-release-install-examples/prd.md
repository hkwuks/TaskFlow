# PRD — 自动更新并校验双语固定版本安装示例

> Task version: v1
> Status: completed

## Goal

后续发版只输入一次版本，既有中英文固定版本安装命令自动更新，漏改或误改可以在发布前发现。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

`v1.3.6` 的版本号、标签与 catalog 正确，但两份 README 的示例仍是 `v1.3.5`。隔离地把 `v1.3.7` 双语 Codex 命令改回旧版本时，`release-check --prepare` 仍返回 0，因为原读取器只读 `# ... Version:`。`v1.3.7` 当前的安装命令已手动更正。

## Requirements

- 按现有公开安装命令的形状识别 Claude Code 标签、Codex `--ref`、Git 检出标签及目录名、CodeBuddy 本地目录和 dsh 本地路径；Trae 使用同一检出。
- `release-version` 与 `release-check` 共享这一识别规则。两个 README 分别核对，旧、缺失或格式错误的固定版本示例不能通过。
- 普通未固定版本的说明及历史内容维持原样，不增加运行时依赖，不改已发布标签。

## Acceptance Criteria

- 真实双语示例的所有安装引用随测试版同步。将任一语言的 Codex ref、clone 目标或宿主本地路径改旧，或删掉应有的固定版本命令，检查失败。

## External Facts
- Depends on external facts: no
- Why not: 事实和验收以 `hooks/release-version`、`hooks/release-check`、`README.md`、`README.zh-CN.md`。 为准。

## In Scope

改 `hooks/release-version`、`hooks/release-check`、必要的共享读取逻辑和既有发布回归。以两个 README 的真实命令做隔离测试。

## Out of Scope

不发布新版本，不修改历史 Release，不安装插件或修改五个宿主的本机配置。

## Risks / Deferred Items

运行现有回归入口和本机隔离 fixture，保留五宿主安装文档级证据。

## Open Questions

用户已确认行为边界和本地验收方法。
