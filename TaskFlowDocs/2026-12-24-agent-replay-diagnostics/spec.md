# Spec — Build two-layer fixture replay and diagnostic logging coverage for all supported
> Task version: v1

## Objective and Success Criteria

- 将七宿主的门控回放与运行时诊断分层：合成或脱敏事件用于确定性断言，诊断只供授权开启后的排查。

## Architecture Boundaries and Responsibilities

- 宿主配置负责订阅官方支持的事件和调用入口；diagnostic-event 负责将宿主实际事件映射到现有固定白名单；测试通过真实配置及其对应命令或协议边界检查，不伪造宿主执行结论。
- 仓库 CI smoke 负责跨平台测试执行；Skill 不作为运行时日志来源。

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

- 使用现有 diagnostics enable/events/export 和五字段日志，不新增敏感信息；映射必须识别宿主的事件与工具字段，未知事件安全忽略。
- 每个宿主建立可重复执行的正反例：会话上下文、读操作放行、受保护写入拒绝、满足条件写入通过（仅宿主支持的入口），以及诊断关闭/开启/脱敏。输入样本来源与协议版本可追溯。
- 诊断 worker 继续脱离宿主调用运行，不等待磁盘写入；错误不得改变宿主决策。

## Invariants and Compatibility

## Validation and Error Semantics

- 未安装、无凭据、没有无需模型的真实宿主入口均明确记录为未覆盖，不阻碍无 LLM 合成测试，但不得标为真人宿主通过。
- 回归要验证事件分类和无敏感内容，且已有诊断格式、导出、停止和错误容忍行为不变。

## Code and Test Constraints

- 先以真实配置与样本建立失败夹具，验证诊断差异，再修改宿主接线或适配；独立复查每个宿主的官方协议与实际可用配置。

## Design Decisions and Alternatives

## Open Questions
