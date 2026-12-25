# 统一 Gemini 配置与 Release 附件标签
> Task version: v1
> Status: completed

## Goal

保留 Gemini Release 安装方式，让发行附件的名称明确包含 Gemini，并核实独立源码目录的用途。

## Task Kind

- Kind: capability

## Background / Confirmed Facts

## Requirements

- 保留 Gemini 扩展名与现有安装，避免让用户重复安装。
- 附件名称包含 Gemini，仍能按平台自动选择；不修改既有发布附件。
- 不让 Gemini 配置覆盖其他 Agent 的 Hook。
- 清单放在 `.gemini-plugin/`，Hook 配置放在共享 `hooks/`，发布包内路径不变。

## Acceptance Criteria

- 三平台产物名称明确且可由 Gemini 的实际选择规则匹配；打包内容包含正确配置和共享代码。
- 双语安装说明、发布说明和构建测试与实际产物一致。

## External Facts

- Depends on external facts: yes
- Source: https://geminicli.com/docs/extensions/releasing/
- What it settled: Gemini 采用平台加扩展名的发行包名，包内清单位于根目录。
- Source: https://cli.github.com/manual/gh_release_upload
- What it settled: GitHub CLI 支持为上传附件指定独立显示标签。

## In Scope

## Out of Scope

## Risks / Deferred Items

## Open Questions
