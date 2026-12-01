# 开发工作树管理
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Related Todos

- Primary Todo accepted: yes
- TF-20261201-643914（主项）：多会话释放及交接已通过本地集成验证，验收后随本 PR 归档。
- TF-20261201-062ae8：远端基线检查已通过本地集成验证，验收后随本 PR 归档。

## Skills / Tools Used

- [PRD] Unaided — considered: requirements elicitation；结合用户对多会话及接管的逐项裁定。
- [Spec] Unaided — considered: architecture and design；核对现有交接日志、锁与 Git 工作树边界。
- [Plan] Unaided — considered: work breakdown；先确定基线，再串接每个持有者的生命周期。
- [Test] Unaided — considered: testing strategy；用独立 Git 仓库构造多写入者、远端推进与中断。

## Preconditions

依据 CONTRIBUTING.md、CODE_STYLE.md 和仓库文档索引，变更面向所有插件用户的 hooks 和 Skill。开发位于 feature/2026-12-01-worktree-ownership，基线 f9f2ae0。

## Plan Review

- Verdict: sound
- Coverage: 覆盖自动与显式登记、最后释放、记录失效、手工解除、交接和两个建分支入口。
- Verifiability: 逐步核对会话集合和 Git 引用；并发操作后核对获准方与被拒方。
- Layer ownership: 宿主传递身份，工作树锁保护占用及交接，显式开发命令检查远端。

## Approval

- Status: approved
- Approved by: 用户
- Approved at: 2026-12-01 11:29 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan

## Steps

### Step 1 — 实现并验证两个开发入口

- Goal: 安全交接工作树并从已核实的主仓提交创建开发分支。
- Dependencies: 已有归档交接脚本和宿主 SessionStart。用户确认所选基线与目标远端必须一致，落后先快进；分支必须先于规划文档创建。
- Files: hooks、skills/taskflow、贡献指南。
- Implementation checklist:
  - [x] 实现占用集合、交接、基线和使用指引。
  - [x] 验证并发、遗留占用和远端变动。
- Acceptance: 逐项核对 PRD 验收条件。
- Verification: Git 集成夹具、脚本检查和已有交接恢复回归。
- Rollback: 回退该任务提交；保留本地占用记录及待恢复日志。
- Status: done

## Verification / Review

- 2026-12-01 Step 1: 多会话领取与单独释放、遗留会话核实、交接故障恢复、所选远端基线与规划前置检查通过。

- Git for Windows：两个会话分别进入和释放；宿主 SessionStart 事件登记第二个会话；只移除指定的遗留会话，旧观察值在会话再次进入后失效。
- 同时领取同一已释放工作树仅一方成功。释放后 HEAD 变更、未完成任务、持锁、交接日志及损坏记录均不能自动交接。
- 本地 integration 跟踪远程 stable：远端单独推进导致创建失败，快进后新分支的 HEAD 等于远端提交。多远端歧义、断网和纯本地分别覆盖。
- 基础检出和 detached HEAD 在创建本地或远程任务计划前被拦截；受支持的直接文档写入事件也有对应检查。已运行隔离、入口提醒、候选发现、文档许可、技能验证及 Git 差异检查。
- 以上为本地 Git 及宿主事件夹具验证。发布版真实宿主仍待验证。

- 代码提交 `5d36852` 通过 [Hooks 工作流](https://github.com/hkwuks/TaskFlow/actions/runs/46571414523)。Ubuntu、macOS、Windows 三项 smoke、evals 和 Todo 合并审计通过。
- PR 模板核对：Summary 对应 PRD 中两项目标；Traceability 对应归档目录及两个 Todo；Verification 对应本节与 CI；Review boundaries 限于协作会话和受支持的宿主事件。目标为 hkwuks/TaskFlow 的 main。

## Follow-ups
