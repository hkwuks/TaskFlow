# Spec — Codex 工作树迁移
> Task version: v1

## Objective and Success Criteria
归档工作树优先复用。无候选时迁移新创建的工作树并核实其归属。

## Architecture Boundaries and Responsibilities
Codex 负责默认位置创建和聊天附件，TaskFlow 负责项目工作树选择、迁移、锁和验证。

## Project Structure / Affected Files
hooks/start-worktree、hooks/worktree-owner、hooks/reuse-worktree、共享 Skill 和宿主测试。

## Interfaces, Data Flow, and Contracts
记录源、目标、分支、提交、会话和操作阶段。移动后核对 Git 目录、分支和提交，再写占用记录和关联聊天。

## Invariants and Compatibility
不覆盖现有目录，不删除旧请求。其他宿主沿用既有入口。

## Validation and Error Semantics
正常移动失败后先核实源目标与写入者，再允许文件移动和 Git repair。中断保留恢复信息并停止写入。

## Code and Test Constraints
覆盖五个宿主和 Windows 跨盘、冲突、并发及恢复。

## Design Decisions and Alternatives
Action 移除，旧请求提示用户手动检查。Git move 优先，安全核实后允许文件移动和 repair。

## Open Questions
附件对移动后的路径是否支持需在真实聊天验证。
