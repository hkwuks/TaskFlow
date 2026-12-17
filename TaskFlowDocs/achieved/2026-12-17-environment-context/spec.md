# Spec — 环境快照注入 v1
> Task version: v1

## Objective and Success Criteria

满足 [prd.md](prd.md) 的触发、隔离、失败和宿主验收条件。输出是采集时刻的快照，不是随时间更新的时钟。

## Architecture Boundaries and Responsibilities

- 插件自身行为：SessionStart 输出快照；UserPromptSubmit 只在观测到新的本地日期或会话工作目录时输出刷新。
- 快照采集与去重属于钩子；目标项目选择、权限判断和精确时间判断仍由 agent 负责。
- 缺少可靠会话身份或无法维护状态时不做虚假去重保证；启动仍尽力输出，后续提供明确、可测试的安全退化。

## Project Structure / Affected Files

- `hooks/session-start`、`hooks/prompt-reminder`、宿主钩子配置和必要的共享辅助脚本。
- `hooks/` 中的聚焦测试、现有 smoke/host-parity 验证，以及运行时文档和中英文 README（按实际影响）。

## Interfaces, Data Flow, and Contracts

- 输入使用宿主事件中的 session ID、cwd 和事件类型；按宿主既有格式注入上下文。
- 输出标识采集时间、时区、系统、会话目录及可解析项目根，不能将 Git Bash 的内核标识误称为 Linux 主机。
- 状态按宿主、会话和工作环境隔离；原子操作与并发机制不得等待或阻断会话；不能确定注入已送达时不得承诺恰好一次。
- 缓存仅含判断刷新所需的最少数据，采用受限、可清理的位置，避免项目源码和任务文档；具体位置与生命周期在计划中落实。

## Invariants and Compatibility

- 不新增用户未授权的兼容层或依赖；不修改项目外用户文件或原始规则。
- 系统信息或路径未知时标为未知；拒绝将陈旧时间当作实时事实。
- 对现有宿主钩子行为不得造成阻断；环境快照失败不应吞掉既有提醒。

## Validation and Error Semantics

- 使用可控时间、工作目录、会话和故障输入测试触发矩阵；检查 JSON 输出以及并发和隔离。
- 明确区分合成事件、真实宿主钩子执行和模型实际接收；不可用的宿主与降级单独报告。
- 探明不同宿主的 session ID、cwd、恢复及压缩能力后，再确定各宿主刷新保证。

## Code and Test Constraints

- 使用现有 shell 工具链；Windows、Linux、macOS 路径和时间格式须可验证。
- 聚焦测试后执行相关 smoke 和宿主覆盖检查；验证仓库规定的五个目标。

## Design Decisions and Alternatives

- 不在每个输入重复注入：每个提示只做低开销的状态判断；会话事件和变化时才提供正文。
- 不承诺绝对一次：进程可能在写状态和宿主接收之间失败，须避免把钩子成功输出等同模型收到。

## Open Questions

- 状态具体存储与清理需要依宿主权限、非 Git 项目及并发实证确定，作为计划阶段的首要设计工作。
