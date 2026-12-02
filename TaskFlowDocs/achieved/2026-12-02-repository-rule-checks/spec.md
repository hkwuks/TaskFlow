# Spec — 修复仓库规则提醒和验收漏检
> Task version: v1

## Objective and Success Criteria

- 从发现适用贡献规范到读取、计划与结果记录保持同一个仓库规则来源。把五宿主规则遗漏变成可重现的拒绝。

## Architecture Boundaries and Responsibilities

- 路由索引维护路径与阶段。SessionStart 和既有每轮提醒只输出简短提示。
- CONTRIBUTING.md 保留政策正文，并可声明机器可检查的目标列表。业务适用性由 Plan 说明，用户批准。
- 共享校验器验证结构、引用和批准时的基线。approve 与 completion-gate 调用同一校验器，直接 archive 继承已有共享入口。

## Project Structure / Affected Files

- hooks/repository-docs-context、hooks/prompt-reminder、hooks/task、hooks/completion-gate、对应共享检查和回归；CONTRIBUTING.md、TaskFlowDocs/repository-docs/index.md、项目内技能和运行时说明。

## Interfaces, Data Flow, and Contracts

- 贡献规范的 `## TaskFlow required checks` 下，一条 `- <rule-id>: <target-id>, ...` 声明须核对的目标；读取当前 checkout 的源规则。每项必须有唯一稳定 ID，目标不得重复。
- Plan 用 `## Repository Rule Checks` 为每条声明给出 applies 或带具体理由的 not-applicable；每个 applies 目标须有且只有一条计划验证办法和真实 Step 引用。
- 批准原子更新 Plan 时记录结构化规则与适用性、目标和 Step/验证办法的摘要。完成时重复核对同一快照。改变计划义务或声明集则要求先复核适用范围与批准，不能靠删除源规则、检查节或改为不适用绕过。
- 结果记录给出每个适用目标的 verified 或 unsupported，引用任务目录内可检查的非空证据小节。unsupported 的证据记录宿主机制、来源与替代入口。未知和未实测留在进行中。允许多条证据共用文件，引用的目标小节分别可检查。
- 只有仓库声明或批准记录已显示有声明时启用结构化检查。无声明仓库继续现有审批和完成语义。

## Invariants and Compatibility

- 不从全局设置、宿主私有配置或任意 Markdown 正文自动推断要求。不修改归档中的旧任务。
- 只读校验失败保持 Plan、PRD、Todo 和归档状态原样。路径在当前 checkout 和任务目录内，证据不得经符号链接越出。
- 不改变普通任务的审批字段和五个宿主现有的事件接线契约。已声明任务补齐规则状态后才能关闭。

## Validation and Error Semantics

- 缺声明目标、计划步骤、适用性理由、被批准条目的变更、非法路径或完成证据缺失，均报告具体规则及目标。对 fenced 示例、重复字段和歧义声明采用严格解析。

## Code and Test Constraints

- Bash 与已有 CLI 工具，离线可运行。以合成仓库调用正式 approve、complete、archive，另复核五种受支持宿主的封装。保留现有核心流程回归。

## Design Decisions and Alternatives

- 选定可选择启用的结构化声明。普通贡献规范仍由 Agent 阅读；机器检查信号来自仓库明确声明的规则，不做语言猜测。

## Open Questions

- 无。
