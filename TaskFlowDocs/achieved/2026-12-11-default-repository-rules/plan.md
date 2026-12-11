# Plan — 修复默认仓库规则漏提醒
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

- `TaskFlowDocs/repository-docs/index.md` 路由至 `CONTRIBUTING.md` 和 `CODE_STYLE.md`。已读两份文件，按工作树隔离、五宿主逐项验证、Bash 与 CI 约定实施。
- `hooks/prompt-reminder` 的入口与 planning 分支，`hooks/repo-rules` 的只读与写入入口，以及 `hooks/task` 的 promote 和 approve 分支。

## Related Tasks

- `TaskFlowDocs/achieved/2026-12-02-repository-rule-checks/` 已实现已有规则路由和结构化声明检查，本任务补齐缺失规则的选用流程。

## Skills / Tools Used

- [PRD] Unaided — none applied; considered: root cause investigation.
- [Spec] Unaided — none applied; considered: architecture and design specification.
- [Plan] Unaided — none applied; considered: work breakdown.
- [Test] Unaided — none applied; considered: testing strategy.

## Preconditions

- v1 获得用户批准后实施。隔离工作树基线已核对远程 main。
- 使用现有模板。缺项或暂缓只记录本项任务范围内的真实决定。

## Plan Review

- Verdict: sound
- Coverage: Step 1 覆盖 A1、A3 和 A5 的提示路径。Step 2 覆盖 A2、A4 和 A5 的批准路径。
- Verifiability: 真实命令以仓库外目录、无规则 Git 项目和声明式子项目为输入。检查命令输出、脚手架创建先后、审批前后文件、运行结果和五种事件夹具。
- Layer ownership: 共享命令解析目标和规则文件，Agent 和用户处理规则是否适用，Plan 保存决议，批准命令核验完整性。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-11 16:58 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 2427add769cad07de094505775842c3a7fdf5e47

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 用发布接线对应的 Claude Code 提交事件与显式项目命令验证缺项指引。
- host-coverage/codex: Step 1 | 用 Codex 接线、Windows 启动器或现有 Git Bash 入口验证跨目录规则发现。
- host-coverage/codebuddy: Step 1 | 用 CodeBuddy 事件输入和同一显式项目命令验证缺项指引。
- host-coverage/dsh: Step 1 | 用 dsh 桥接输入和同一显式项目命令验证输出。
- host-coverage/trae: Step 1 | 用实际清单接线和无 cwd 的事件输入验证工作目录回退。

## Steps

### Step 1 — 在目标项目选择及提升时检查缺项

- Goal: 用真实项目路径在首次计划前发现规则，去掉对标题语言的依赖。
- Dependencies: 用户批准 v1。
- Files: hooks/repo-rules、hooks/task-workspace 和工作树入口、hooks/task、hooks/prompt-reminder、TaskFlow Skill。
- Implementation checklist:
  - [x] 实现根级和项目级来源检查，连接工作树选择及提升的早期提醒。
  - [x] 重放跨目录、中文计划和五种宿主事件，接入现有冒烟。
- Acceptance: A1、A3，以及 A5 的入口核对。
- Verification: 在隔离 Git 夹具上运行实际 rule helper、worktree start、task promote 和五种提交事件。
- Rollback: 恢复入口调用及提醒文本，保留源规则与已有任务。
- Status: done

### Step 2 — 在批准时核对已做决定

- Goal: 批准前核对仍然缺失的开发规则。
- Dependencies: Step 1。
- Files: hooks/repo-rules、hooks/task、任务模板与规则文档、现有批准回归。
- Implementation checklist:
  - [x] 按文件核对采用结果、可定位的替代文件或用户暂缓。
  - [x] 验证待批准旧计划、已批准任务的普通执行入口，以及已有规则检查。
- Acceptance: A2、A4、A5。
- Verification: 用真实 task approve 比对拒绝前后的计划；运行聚焦回归、Windows 检查和 git diff --check。
- Rollback: 独立撤回新增批准核对，已有仓库声明仍由原检查处理。
- Status: done

## Checkpoints

- 当前开发工作树从核对后的 main 提交建立。

## Verification / Review

- GitHub Hooks 在 ee208d71dc45a68156d5c919aa65d3aa852694ff 上通过 Ubuntu、macOS、Windows 冒烟及该分支的其他适用检查。记录见 [GitHub Actions](https://github.com/hkwuks/TaskFlow/actions/runs/48755984140)。

- 2026-12-11 Step 2: 真实审批回归通过，未处理的缺项会拒绝并保留原 Plan，采纳、可定位替代和明确暂缓可通过。

- 2026-12-11 Step 2: 已接入批准检查，运行批准拒绝、替代、暂缓和继承回归。

- 2026-12-11 Step 1: 从原聊天目录向真实 sm 指定目标，显示两份默认模板命令；五个宿主的合成事件通过。

- 2026-12-11 Step 1: 进入目标项目后提示缺失规则并验证所有宿主入口

- `bash hooks/test-repository-rule-checks <temp-fixture>` 在 Windows Git Bash 通过。真实命令覆盖仓库外聊天进入目标、中文计划、缺失或重复决议被拒且 Plan 不变、获准路径和暂缓、已有审批继续执行、作用域继承及已有结构化规则归档检查。
- 从原聊天目录对真实 `sm` 运行只读 `repo-rules preflight --root <sm-root>`，核对两份缺项和模板入口。
- Windows 冒烟已通过 Codex 清单启动命令、启动器参数、SessionStart、Lifecycle 和基础写入护栏。五宿主合成事件和入口证据见 `reference/host-rules.md`。
- `quick_validate.py skills/taskflow`、相关 Bash 脚本语法和 `git diff --check` 通过。

- host-coverage/claude-code: verified | reference/host-rules.md
- host-coverage/codex: verified | reference/host-rules.md
- host-coverage/codebuddy: verified | reference/host-rules.md
- host-coverage/dsh: verified | reference/host-rules.md
- host-coverage/trae: verified | reference/host-rules.md

## Change Log

- v1 记录依据用户确认的规则范围、子项目继承及待批准计划处理时机。
- PR #168 的 Ubuntu 冒烟发现缺陷类型夹具把默认规则留成未跟踪文件，导致首次基线检查拒绝。将规则文件纳入夹具的基线提交。

## Follow-ups

- 已收到用户同意合并 CI 通过的 PR，本任务归档随 PR #168 提交。

## Version History

- v1 — planning.

## Pull Request

- Summary and scope: 默认仓库规则发现、目标工作区和批准核对。任务记录见本目录。
- Base and target: main @ 418628d，hkwuks/TaskFlow。
- Verification and review boundaries: 见 Verification / Review。三平台 CI 已通过，合并已获用户同意。英文 PR #168 包含完整任务归档。
