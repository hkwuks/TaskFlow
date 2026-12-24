# Optimize CI latency with isolated parallel Windows tests and verifiable local-re
> Task version: v1
> Status: in_progress

## Goal

Optimize CI latency with isolated parallel Windows tests and verifiable local-result reuse

## Task Kind

- Kind: capability

## Background / Confirmed Facts

## Requirements

- 保留现有三平台和 Windows 测试覆盖，优先通过隔离作业并行缩短关键路径。
- 用户选择信任本人上传的本机结果；CI 必须核实仓库所有者身份、提交、测试分片及系统和工具版本，不匹配时照常运行。
- Windows 分片失败、跳过或缺失时，禁止将整套 smoke 标记为可复用。
## Acceptance Criteria

- 核心检查和夹具在独立运行器执行，默认本地完整命令仍覆盖全部内容。
- 测试覆盖所有分片成功与缺失、失败、跳过及旧工作流记录的拒绝复用。
- 报告实际结果，合并前不得将合成或本地结果冒充云端通过。
## External Facts

- Depends on external facts: yes
- Source: https://docs.github.com/en/actions/reference/security/secure-use
- What it settled: 公共仓库的自托管执行环境不能假定等同干净的 GitHub 托管运行器。

## In Scope

## Out of Scope

## Risks / Deferred Items

## Open Questions
