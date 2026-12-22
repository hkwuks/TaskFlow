# 扩展 Agent 兼容并检查现有 Agent 最新版
> Task version: v1
> Status: completed

## Goal

扩展 Agent 兼容并检查现有 Agent 最新版

## Task Kind

- Kind: capability

## Background / Confirmed Facts

## Requirements

- 新增 Gemini CLI 和 GitHub Copilot 安装与完整任务工作流，宿主不支持的能力说明限制和可用替代。
- 核对 Claude Code、Codex、CodeBuddy、dsh、Trae 最新版本及其安装、事件与输入输出契约，修复可复现的不兼容。
- 宿主未安装或未登录时执行契约和自动化测试，明确记录真实宿主验收缺口。

## Acceptance Criteria

- 新增宿主的安装、提示、门控放行与拒绝均有验证，并区分 CLI 与云端能力。
- 五个已有宿主分别记录版本、证据、结果和限制；不将模拟测试写成真实宿主实测。
- 三平台 CI 覆盖新增配置及事件回归。

## External Facts

- Depends on external facts: yes
- Source: https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/reference.md
- What it settled: Gemini 使用 BeforeTool，需将事件和决策映射到现有门控。
- Source: https://docs.github.com/en/copilot/reference/hooks-reference
- What it settled: Copilot CLI 与云端事件和执行环境有区别，需分别核实。
- Why not: 不适用。

## In Scope

- Gemini CLI、Copilot CLI 及其能力边界；核对 Copilot 云端。五个现有宿主版本审计。

## Out of Scope

- 未经授权升级用户安装的宿主或修改其登录配置。

## Risks / Deferred Items

## Open Questions
