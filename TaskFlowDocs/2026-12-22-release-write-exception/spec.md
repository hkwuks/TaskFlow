# Spec — 为 TaskFlow 基础工作区写前防护设计可验证的发布例外，避免
> Task version: v1

## Objective and Success Criteria

在保留基础工作区开发写入护栏和发布提交审批的前提下，消除已授权发布与可观察编辑之间的冲突。

## Architecture Boundaries and Responsibilities

- 发布过程定义可修改的文件、步骤和最终提交；护栏判定可观察的写入，不凭目标后缀或 Agent 自述放行。
- 宿主事件、用户授权、流程状态和 Git 数据分别记录其来源；同权限本地状态不视为不可伪造的安全边界。
- 宿主无法提供可核实的授权信号时，不声称具备该能力；保留可解释的显式处理方式。

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

- 仓库以 `.taskflow/release-files` 列出允许请求确认的发布文件路径。`base-document-permit release-begin` 按会话记录两小时有效的发布意图；`release-end` 撤销本会话意图。意图本身不是授权。
- Claude Code、CodeBuddy、dsh 桥接及 Copilot 可交由宿主对每次操作请求用户确认；Copilot 无交互时拒绝。Codex 官方文档说明 PreToolUse `ask` 尚不支持，因此 Codex 保持拒绝，使用原有用户签发的单次许可。Gemini 和未验证宿主同样保守拒绝。
- 仅允许范围内可解析文件编辑提出确认请求；跨范围、移动、删除、缺会话、过期或配置异常一律拒绝。底层本地文件不可作为同权限进程的安全边界。

## Invariants and Compatibility

- 普通开发、混合目标、删除和移动不可借发布例外自动放行。
- 覆盖已支持的七个 Agent；区分实际事件、合成事件和不可观察路径。

## Validation and Error Semantics

- 覆盖发布范围内外文件、并发、过期、失败后重试与取消；中断后不得默默扩大允许范围。
- 发布流程的版本检查、提交确认、标签和远程状态检查不因例外而降低。

## Code and Test Constraints

## Design Decisions and Alternatives

## Open Questions

- Codex 未来是否提供可靠可交互的 Hook 确认接口需跟随宿主实际支持；本次不声称已经实现。
