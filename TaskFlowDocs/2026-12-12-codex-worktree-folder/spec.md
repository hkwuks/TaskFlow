# Spec — Codex 工作树入口与 Action 兜底目录

> Task version: v1

## Objective and Success Criteria

直接入口和项目 Action 对同一个 Git 项目使用同一份目录规则。用户点击后创建的位置和 Agent 验证的路径可预先确认。

## Architecture Boundaries and Responsibilities

- Agent 在项目的主检出运行已安装的 `task-workspace start`。宿主负责该命令的权限审批。TaskFlow 继续负责基线检查、归档工作树复用、创建和占用。
- Action 保存经确认的创建请求，并委托同一 `start`。回读继续检查 Git 根、分支、请求的会话、基线和真实路径。
- 变更属于 `skills/taskflow/` 和 `hooks/` 的插件行为与指引。

## Project Structure / Affected Files

`hooks/start-worktree`、现有共享工作树代码、`hooks/codex-worktree-action`、其既有回归，以及 TaskFlow 技能和运行参考。

## Interfaces, Data Flow, and Contracts

- 共用工作树目录规则优先使用 `TASKFLOW_WORKTREE_DIR`。未指定时默认 `.worktrees`，项目已有的单数目录按现行规则识别。目录仍限制为 Git 根下的合法名称。
- `action prepare` 固定解析结果到新请求。之后的 `run`、`status` 以请求保存的目录构造目标，并将该值传给 `start`。保留原分支、基线、会话、子项目和并发锁。
- 当前请求保存在 Git 根固定的 `.taskflow/local/codex-actions/`。该目录用局部忽略规则存放会话请求和请求锁。准备请求只需项目写权限。若已有目录不满足本地存储条件，提示检查后重试。
- 遇到旧格式或只有旧请求时提示在原聊天重新准备。已创建的工作树通过既有 Git 和 TaskFlow 接续机制核验。当前格式的重复执行沿用已匹配的创建结果。

## Invariants and Compatibility

- 运行时不重新猜测已准备请求的目录。非法目录、冲突或不可核实的项目身份要在创建前报错。
- 拒绝链接或不在预期 Git 根下的请求存储和目标工作树路径。忽略规则只为新建或可确认空的本地存储初始化，现有目录内容和普通项目忽略文件保持原样。
- 新格式只接受带目录的请求。旧请求和旧工作树留作检查和接续。
- Action 兜底是用户触发路径。基线、占用和已有目标错误依原有规则处理。

## Validation and Error Semantics

保留 CLI 命令和退出约定。测试有效的三种路径、忽略边界、重试、权限提示和原有宿主入口。把是否可在当前聊天直接运行交给宿主规则及实际审批结果。

## Code and Test Constraints

优先复用共享 Bash 工作树入口。用既有集成夹具测试请求重读和真实 Git 注册，并核对五宿主的公开入口。

## Design Decisions and Alternatives

请求存储与目标目录分开。固定的本地请求位置让 Codex 的集成终端能够发现请求，也避免为准备请求申请 Git 元数据写权限。目录决定存入本地请求，使不同终端之间的环境差异不会改变目标。

## Open Questions

无。
