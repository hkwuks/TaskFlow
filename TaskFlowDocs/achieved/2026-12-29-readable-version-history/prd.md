# 简化任务版本变更记录
> Task version: v1
> Status: completed

## Goal

版本变化集中在 Plan 内以可读文字记录，不再新建重复的 version.md。

## Task Kind

- Kind: internal

## Requirements

- 用自然语言记录变更原因、变化、保留事项和验证影响，指向可恢复的旧版资料。
- 新升版不生成 version.md 或逐行映射；保留非 Git 文档恢复能力。
- 保留批准及版本基线边界，不批量改写已有历史文件。

## Acceptance Criteria

1. 升版生成可读记录入口及可恢复的旧版资料，不产生新的 version.md。
2. 批准检查不要求逐行映射，缺少变更记录时不能批准，旧资料得到保留。
3. 多次升版和非 Git 场景通过针对性回归；说明与行为一致。

## External Facts

- Depends on external facts: no
- Why not: 实际行为由 `hooks/version` 和 `hooks/test-version-inheritance` 定义。

## In Scope

- TaskFlow 的升版、批准检查、测试和相关用户说明。

## Out of Scope

- 修改历史任务、发布和安装。

## Risks / Deferred Items

- 机器不能验证自然语言的语义覆盖，仍需对照旧版本审阅。

## Open Questions

- 无。