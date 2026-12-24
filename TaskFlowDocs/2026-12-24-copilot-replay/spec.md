# Spec — Copilot replay and diagnostic integration
> Task version: v1

## Objective and Success Criteria

## Architecture Boundaries and Responsibilities

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

- Copilot PascalCase events feed the existing asynchronous diagnostic-event worker; no new diagnostic schema or raw payload persistence.
- Synthetic session, write, edit, tool result, malformed and read events use documented field shapes.

## Invariants and Compatibility

- Preserve default-off, bounded, nonblocking behavior and fixed export allowlist.
- Do not change other host configurations or claim synthetic replay proves host loading.

## Validation and Error Semantics

## Code and Test Constraints

- 先验证缺失接线导致失败，再验证修复；覆盖隐私、放行和拒绝。

## Design Decisions and Alternatives

## Open Questions
