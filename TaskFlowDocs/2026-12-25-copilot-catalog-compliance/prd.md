# Fix Copilot catalog quality gates and complete official submission
> Task version: v1
> Status: planning

## Goal

Fix Copilot catalog quality gates and complete official submission

## Task Kind

- Kind: defect

## Background / Confirmed Facts

- 官方目录投稿 #7454 的 `v1.3.13` 被规范、版本、安装和 Skill 长度四项阻断；检查固定了不可变版本。
- `v1.3.14` 的共享 Skill 有 534 行，根插件清单仍是 legacy 格式，没有标准版本字段。

## Requirements

- Skill 正文少于 500 行，迁移而非删除规则，阶段指引明确何时读取引用。
- 根 Copilot 插件符合 Agent Plugins 1.0，按官方约定提供 Copilot Hook，同时保留共享 Skill 及七宿主行为。
- 正式版本更新时同步根清单版本；验证目录质量门、实际安装及各宿主配置。
- 合并并发布经验证版本后更新现有投稿的不可变版本信息，触发官方重检并核对结果。

## Acceptance Criteria

- 目录标准清单、Vally、安装、版本与 ref/SHA 检查通过；无适用问题时进入维护者评审，最终收录取决于目录维护者。
- 七宿主测试保持通过，所有指向迁移指引的路径有效；不改用户的全局插件配置。

## External Facts

- Depends on external facts: yes
- Source: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference
- What it settled: Agent Plugins 标准清单和 Copilot Hook 的规范路径。
- Source: https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md
- What it settled: 目录外部投稿的质量门及提交流程。

## In Scope

## Out of Scope

## Risks / Deferred Items

## Open Questions
