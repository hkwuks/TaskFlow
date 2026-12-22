# Spec — 扩展 Agent 兼容并检查现有 Agent 最新版
> Task version: v1

## Objective and Success Criteria

## Architecture Boundaries and Responsibilities

- 保留 TaskFlow 共享流程与核心检查；宿主接入负责将生命周期事件、工具名、参数和响应转换成其原生契约。
- Gemini 使用扩展及 BeforeTool/AfterTool；Copilot 按 CLI 插件和原生 Hook 契约接入，云端另行核实。
- 官方 Gemini 扩展规范固定读取扩展根下 hooks/hooks.json；仓库该路径已用于 Claude，需设计各自隔离的安装包布局，不能覆盖已有文件。
- Copilot 官方文档说明 PascalCase PreToolUse 支持 Claude 风格输入及工具别名；先验证该路径是否足够，避免预设必须做协议转换。
- 现有 capability-gate 仅识别 PreToolUse，不能直接把 Gemini 事件交给它而假定生效。适配必须验证可观测写入和不可观测入口的回退。

## Project Structure / Affected Files

- 新宿主清单与配置、hooks 适配及宿主夹具；skills/taskflow/references/runtime.md；双语 README；发布版本检查及 CI 相关入口。

## Interfaces, Data Flow, and Contracts

## Invariants and Compatibility

## Validation and Error Semantics

- 逐宿主校验事件来源、路径、会话、工具输入及拒绝响应；覆盖空输入、错误、非任务文件和正常放行。
- 明确不可观测事件、超时及失败的宿主行为；避免把失败当作成功。

## Code and Test Constraints

## Design Decisions and Alternatives

- 优先复用现有机制，只有宿主契约确有差异时才做必要转换；不增加通用插件框架或额外依赖。

## Open Questions
