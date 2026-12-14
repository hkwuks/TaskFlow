# Plan — Codex 工作树迁移
> Task version: v1
> Status: completed

## Spec Pointers
- spec.md

## Reference Pointers
- hooks/start-worktree
- hooks/reuse-worktree
- hooks/codex-worktree-action

## Related Tasks
- TF-20261211-d8473c

## Skills / Tools Used
- [PRD] Declared `agent-skills:spec-driven-development` — purpose: 分解需求；outcome: succeeded；incorporated: 定义迁移和失败验收。
- [Spec] Declared `agent-skills:spec-driven-development` — purpose: 界定接口；outcome: succeeded；incorporated: 明确各组件职责与状态校验。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 排列步骤；outcome: succeeded；incorporated: 先验证迁移再接入宿主。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 设计回归；outcome: succeeded；incorporated: 设计失败、恢复和并发测试。

## Capability Contributions
- [PRD] `agent-skills:spec-driven-development` | prd.md#Acceptance Criteria | 将成功条件拆为创建、恢复和聊天关联。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 定义迁移前后的身份验证。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 迁移与恢复 | 将迁移日志与冲突验证安排在接入之前。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — 验证 | 覆盖失败恢复与五宿主。

## Preconditions
用户确认移除 Action 并保留旧请求。跨盘失败可在核实后使用文件移动和 Git repair。聊天关联是完成条件。
插件行为层，检查五个宿主。

## Plan Review
- Verdict: sound
- Coverage: 覆盖复用、新建、恢复、旧请求和聊天关联。
- Verifiability: Git 夹具和 Windows 真机验证。
- Layer ownership: Codex 创建和关联，TaskFlow 管理迁移及锁。

## Approval
- Status: approved
- Approved by: user
- Approved at: 2026-12-14 18:55 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 447594437884dd98bd481ae206de301e7def092a

## Repository Rule Checks
- host-coverage: applies
- host-coverage/claude-code: Step 3 | 验证常规入口与共享测试。
- host-coverage/codex: Step 3 | 验证迁移、聊天附件与失败恢复。
- host-coverage/codebuddy: Step 3 | 验证常规入口与共享测试。
- host-coverage/dsh: Step 3 | 验证常规入口与共享测试。
- host-coverage/trae: Step 3 | 验证常规入口与共享测试。

## Steps

### Step 1 — 迁移与恢复
- Goal: 安全迁移已创建工作树并保留中断记录。
- Dependencies: 远端基线校验与锁。
- Files: hooks 工作树入口。
- Implementation checklist:
  - [x] 实现并验证日志、跨盘复制、Git repair 与安全校验。
- Acceptance: 无覆盖，可恢复。
- Verification: 并发、跨盘及中断夹具。
- Rollback: 根据日志恢复源路径。
- Status: done

### Step 2 — 宿主入口
- Goal: 移除 Action 入口并接入 Codex 迁移。
- Dependencies: Step 1。
- Files: hooks、Skill 和文档。
- Implementation checklist:
  - [x] 发现旧请求时提示并保留。
- Acceptance: 五宿主仍可运行。
- Verification: 共享入口回归。
- Rollback: 回退入口变更。
- Status: done

### Step 3 — 验证
- Goal: 核验聊天关联和五宿主。
- Dependencies: Step 2。
- Files: 测试和计划。
- Implementation checklist:
  - [x] 运行 CI 夹具和 Windows 真机验证。
- Acceptance: 实际路径、占用与附件均正确。
- Verification: Git worktree list、ownership 和附件结果。
- Rollback: 保留失败现场。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-14 Step 3: Final commit 091ce6e: Windows, Ubuntu, macOS CI passed (https://github.com/hkwuks/TaskFlow/actions/runs/49309477505); Codex live attachment tested; other hosts covered by fixtures.

- 2026-12-14 Step 3: afc6057 三平台通过；硬链接保护本地通过，最新提交 CI 待验证。

- 2026-12-14 Step 3: Windows、Ubuntu、macOS CI 49304002505 通过；五宿主入口及 Codex 真机证据见 reference/host-validation.md。

- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md


- 2026-12-14 Step 3 初始记录：当时本地验证通过，CI 尚未完成。

- 2026-12-14 Step 2: 入口和文档更新，旧请求提示测试通过。

- 2026-12-14 Step 1: 真实跨盘迁移和中断接续通过。

- Windows 真机使用隔离 Git 仓库，在默认目录创建并关联，跨盘复制、Git repair、删除已验证源、新路径关联、计划回执及会话占用均通过。两种中断接续实测通过。
- 多会话与目标冲突实测阻断。文件内容、显式 ACL、时间、附加数据流和旧请求测试通过；Git 锁及宿主提示夹具通过。
- 已核对 Claude Code、Codex、CodeBuddy、dsh、Trae 的共享入口；除 Codex 外未实测各自聊天界面。提交 afc6057 的 Windows、Ubuntu、macOS CI 已通过；其后增加的硬链接保护需要在最新提交上重新运行 CI。
- 已初始化子模块、符号链接、硬链接和附加数据流会保留源目录并阻断，继承 ACL 按目标目录生效。外部写入者须事先停止。


- 原型阶段验证了文件复制、隐藏 .git、目标冲突、副本变化及附加数据流保护；后续已接入完整入口。


- Windows 真机对照：同一个 Git 测试工作树同盘移动成功，跨盘 git worktree move 报 Permission denied。Windows MoveFileEx 返回 17（不同磁盘）。测试目录已清理。
- 真实任务工作树由 PowerShell Move-Item 跨盘迁移，文件哈希一致，Git repair 成功，原聊天重新关联成功。占用记录需先移除本会话旧位置再领取，现有交接日志仅接受同父目录。
- 早期记录仅覆盖人工迁移；后续已补自动迁移和中断接续验证。


## Change Log

## Follow-ups

## Version History
- v1 — planning.
