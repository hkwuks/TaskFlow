# Spec — 统一 Gemini 配置与 Release 附件标签
> Task version: v1

## Objective and Success Criteria

保持 `taskflow` 扩展身份及平台归档格式，移动仓库源码配置并在 GitHub 发布附件时标明 Gemini 与平台。

## Architecture Boundaries and Responsibilities

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

`tools/build-gemini` 将 `.gemini-plugin/gemini-extension.json` 与 `hooks/hooks-gemini*.json` 组装成归档内的 `gemini-extension.json` 与 `hooks/hooks.json`；其余运行时代码保持共享。

## Invariants and Compatibility

## Validation and Error Semantics

## Code and Test Constraints

- 先验证旧目录不再被依赖，再验证三平台构建、版本检查和七宿主配置回放；发布附件保持原文件名。

## Design Decisions and Alternatives

- 按用户新要求移除顶层 `gemini/`：扩展清单并入 `.gemini-plugin/`，两套 Hook 配置并入 `hooks/`；打包时与共享 hooks 和 skills 组装。
- 不改现有扩展标识 `taskflow` 和官方格式附件文件名；发布时为三个附件设置 Gemini 与平台的可读标签。
- 仅更改后续发行，不修改已发布版本的附件或标签。

## Open Questions
