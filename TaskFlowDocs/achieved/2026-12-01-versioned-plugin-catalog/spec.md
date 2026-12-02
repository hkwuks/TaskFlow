# Spec — 按标签安装同版本 TaskFlow
> Task version: v1

## Objective and Success Criteria

- 从公共标签读取的两份市场目录均能定位同版有效载荷。

## Architecture Boundaries and Responsibilities

- Git 保存不可变标签和确切对象。市场目录负责分发固定源。release-check 从标签对象独立校验。

## Project Structure / Affected Files

- RELEASE.md、hooks/release-version、hooks/release-check、对应回归以及双语 README 安装段落。

## Interfaces, Data Flow, and Contracts

- release-version 从传入的 X.Y.Z 写两份目录的 ref 为 vX.Y.Z。把目录、插件清单和变更日志纳入同一发布提交。批准后创建带注释的 vX.Y.Z，原子推送 main 和标签。
- release-check 的发布验证核对 Git 精确标签、两份目录的 ref、清单和变更日志版本。常规 CI 核对当前目录中的有效版本引用。

- Claude Code 和 Codex 共用已跟踪的目录。CodeBuddy 核对其独立目录及固定入口。dsh 与 Trae 从用户选择的标签取得发布内容，按各宿主支持的安装方式执行。

## Invariants and Compatibility

- 公共标签固定一个提交。发布检查用完整标签引用，拒绝同名分支及重用版本名。清单的产品版本与标签相符，宿主缓存后缀继续校验。

## Validation and Error Semantics

- 找不到标签、版本不匹配、任一目录仍指向其他版本或多写 SHA 时发布检查失败。原子推送不可用时中止发布并交发行所有者处理。

## Code and Test Constraints

- 检查离线。使用无远端的独立 Git 夹具，不影响真实标签和宿主配置。

## Design Decisions and Alternatives

- 市场目录和插件同在版本标签的快照内。目录中的标签名可在提交前写入，由 Git 在安装时解析。

## Open Questions

- 无。
