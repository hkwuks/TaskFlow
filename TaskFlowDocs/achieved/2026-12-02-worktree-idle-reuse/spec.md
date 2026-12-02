# Spec — 已归档工作树的空闲识别与复用
> Task version: v1

## Objective and Success Criteria

可信释放的工作树仅移动路径后，继续成为可信候选。受管理的更新以及恢复写入沿用既有领取和释放。系统继续拒绝无可信依据或有持有者的交接，并给出明确原因。

## Architecture Boundaries and Responsibilities

- `worktree-owner` 判断工作树身份和可信记录。它使用 Git 返回的工作树管理目录、分支和 HEAD，读取当前注册位置。已有状态查询保持只读。
- `start-worktree` 负责候选发现及跳过原因。 `reuse-worktree` 负责加锁、重验、归档核对及事务交接。两处复用同一所有权判定。
- 各 Agent 沿用共享的 shell 入口和写入登记。Agent 在最后一次写入和提交后释放本人，停工期没有正在运行的写入工作时也可以释放。

## Project Structure / Affected Files

- `hooks/worktree-owner`、`hooks/start-worktree` 与既有交接调用方。
- `hooks/test-worktree-ownership`、`hooks/test-reuse-worktree`、`hooks/test-write-entry` 中最贴合的夹具。仓库使用的 Windows 和三平台冒烟入口用于复验。
- `skills/taskflow/SKILL.md` 及适用的现有 hook 使用指引。共用行为在共享文档记录一次。

## Interfaces, Data Flow, and Contracts

1. 读账本并比较 GitDir、分支、HEAD、记录的原路径和当前路径。
2. 路径不同且其他三项相同的候选，只有旧记录可信、无持有者、旧位置已经消失且 Git 注册了目前位置时才有恢复依据。路径移动识别不更改状态文件。
3. 交接端在现有每工作树账本锁内再次检查。通过候选检查后，继续运行归档归属、已提交、Git 工作区与新路径安全检查。实际接收方成功领取时按现有规则记录新路径。
4. 普通领取不会提升未知历史的可信度。必须选用时，沿用 `reuse-worktree start … --confirmed-idle`，由 Agent 核实独立的空闲证据后执行。
5. 状态输出保留首个状态词、观察值和占用会话。需要诊断的检查输出简短原因；调用方不需要解析会话 ID 来决定复用。

## Invariants and Compatibility

- 只改路径的判断不提升 `trusted=no`、损坏和缺失记录的信任。旧位置同时存在或跨工作树管理目录的情况继续保守判断。
- HEAD 在最后一次释放后改变仍为失效。受管理的快进和提交须在本人领取之后完成。
- 用同一账本锁保护登记和交接。任何其他会话仍持有时，普通释放只移除本会话。
- 本任务沿用当前账本格式和命令。未归档任务仍绑定原工作树。宿主的单轮结束事件没有释放权限。

## Validation and Error Semantics

- 复用入口分别报告已登记占用、缺少可信凭据、Git 状态不一致或暂时忙，保留当前拒绝行为。
- 只读观察和后续接管各自执行身份校验。并发领取和未提交文件继续由现有检查拦截。
- 真实的 Digdig 历史账本只读核对，不以修复测试写入它。

## Code and Test Constraints

- 保持 Bash 入口的现有平台边界。优先复用每工作树锁和归档交接检查。
- 定向测试通过真实 Git 的快进、移动、领取、释放与任务接管完成。Ubuntu、macOS 和 Windows 跑仓库现有验证。

## Design Decisions and Alternatives

- 对受管路径移动保留可信释放。普通 Git 位置改名不应该把稳定且可核对的身份降为未知。
- 保留 HEAD 变化与无可信历史的安全条件。Git 历史向前推进无法证明期间没有外部写入者。
- 靠明确的最后写入释放和写入口重新领取处理暂停与恢复。无需引入宿主各自的空闲猜测或计时器。

## Open Questions

- 无待决规则。实际验证如发现不能公开区分的宿主入口，记录证据和限制。
