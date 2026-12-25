# Spec — Fix Copilot catalog quality gates and complete official submission
> Task version: v1

## Objective and Success Criteria

## Architecture Boundaries and Responsibilities

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

- `plugin.json` 使用 Agent Plugins 1.0 标准字段、`version` 和既有扩展名称；共享 `skills/` 仍是规范 Skill 目录。
- Copilot Hook 放到 `com.github.copilot/hooks/hooks.json`，继续调用插件根下共享脚本；更新测试、文档和引用。
- 从 TaskFlow 主 Skill 中完整迁移部分仅在特定阶段使用的段落到仓库已有 references，并在原位置保留明确加载时机。
- 版本生成、校验、发布许可和 CI 影响分类包含新的标准清单；历史已发布版本不更改。

## Invariants and Compatibility

## Validation and Error Semantics

## Code and Test Constraints

- 使用隔离的官方 Vally 和 Copilot CLI，核对实际安装发现、Hook 事件及回归；记录无法验证的宿主。
- 验证 CI、版本更新、七宿主夹具与迁移后的引用；保留现有功能而不是只满足 500 行指标。

## Design Decisions and Alternatives

## Open Questions
