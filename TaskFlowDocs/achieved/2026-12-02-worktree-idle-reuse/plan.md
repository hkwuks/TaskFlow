# Plan — 已归档工作树的空闲识别与复用
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Related Tasks

- TF-20261201-643914：保留已交付的多会话占用、确认和原子交接约束。
- TF-20261201-d77eb7：复用已交付的写入口自动重新领取。两项已归档，本任务处理后续复现的空闲判断。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 从会话和隔离 Git 复现划定可自动恢复、必须确认和主动释放的要求。
- [Spec] Declared `agent-skills:spec-driven-development` — 核对共享账本、候选筛选、交接锁和 Agent 的职责边界。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 先复现并修身份识别，再补操作规则，最后覆盖各宿主入口。
- [Test] Declared `agent-skills:debugging-and-error-recovery` — 用真实 Git 最小夹具区分持有期间的更新、释放后快进和只移动路径，写成回归验收。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 区分可信记录的两类失效成因，把路径移动、HEAD 变化和会话释放拆成独立要求。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 将只读识别与现有锁内交接分开，限定路径和身份需要的证据。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 先让最小回归进入正常交接入口，再验证暂停与重入，最后验证宿主材料。
- [Test] `agent-skills:debugging-and-error-recovery` | plan.md#Checkpoints | 比较外部快进、持有期间快进和纯路径移动的不同预期，防止把未知历史误判为释放。

## Preconditions

- 工作树使用 `.worktrees/2026-12-02-worktree-idle-reuse`，分支 `fix/2026-12-02-worktree-idle-reuse`，开始前核验了远端 `main`。
- 已读取 `TaskFlowDocs/repository-docs/index.md`、`LICENSE`、`CONTRIBUTING.md`、`CODE_STYLE.md` 和 `ROADMAP.md`。使用共享 Bash 入口，在任务 PR 内归档并验证全部已支持宿主，保留本机已有路由改动。
- 用户确认路径移动、历史未知与停工释放的三项决定。实现前请求当前 v1 批准。

## Plan Review

- Verdict: sound
- Coverage: Step 1 对应 A1、A2，Step 2 对应 A3，Step 3 对应 A4。负例保留已登记的其他持有者、已变更的 HEAD 和真正未知的历史。
- Verifiability: 以同一 Git 工作树管理目录和新任务真实领取验证复用。对照以实际退出后的状态和交接拒绝为准。
- Layer ownership: 共享所有权代码解释可信状态，既有锁与交接代码重验并移动。Agent 负责本人停工释放和恢复写入。

## Approval

- Status: approved
- Approved by: User
- Approved at: 2026-12-02 17:55 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 8cb07520f221ccfd8e9ea42c67ccb98a1ab99f57

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 核对打包入口至共享占用管理，验证 Bash 或可用 CLI 入口和现有事件夹具。
- host-coverage/codex: Step 3 | 验证 Windows 入口及真实 Git 工作树流程，核对事件的能力边界。
- host-coverage/codebuddy: Step 3 | 核对已打包 Bash 入口，验证共享流程与手工释放。
- host-coverage/dsh: Step 3 | 核对插件发布材料和共享 Bash 命令，验证常规入口。
- host-coverage/trae: Step 3 | 核对项目 hook 和 Skill 路径，验证显式 Bash 路线。

## Steps

按「识别与真实接管 → 正常释放与重新领取 → 五宿主验证」的顺序推进。

### Step 1 — 保留只移动路径的可信释放

- Goal: 修复 Git 路径移动后的安全候选判断和跳过原因。
- Dependencies: 已复现当前失败。复用现有 GitDir、分支、HEAD、成员和锁。
- Files: `hooks/worktree-owner`、`hooks/start-worktree`、现有定向夹具。
- Implementation checklist:
  - [x] 先用真实 Git 写出路径移动后不能接管的红灯回归。
  - [x] 判断可信移动并接入状态与候选发现，保持现有交接端二次验证和事务。
  - [x] 验证身份不符、原路径仍存在、未知、脏工作树、独立持有者仍被拒绝。
- Acceptance: A1、A2。成功路径实际复用同一个 GitDir，状态查询前后账本哈希相同。
- Verification: `bash hooks/test-worktree-ownership`、`bash hooks/test-reuse-worktree`，记录现有负例及新回归结果。
- Rollback: 回退共享判断、诊断和对应回归。沿用现有账本文件格式。
- Status: done

### Step 2 — 验证最后写入释放和恢复领取

- Goal: 把领取、更新、释放、停工和恢复写入接回 Agent 正常流程。
- Dependencies: Step 1 完成。明确区分本人释放与其他会话占用。
- Files: `skills/taskflow/SKILL.md`、适用的 `hooks/README.md` 与现有写入口夹具。
- Implementation checklist:
  - [x] 写明快进或提交前先领取，最后一次写入和提交后释放本人，恢复写入先领取。
  - [x] 验证已确认的历史工作树经现有确认接管后建立新记录。
  - [x] 验证未归档任务或仍被其他人占用时，释放当前会话不会使它进入其他任务。
- Acceptance: A3。正常流程不需要用户再确认，历史无凭据仅在必须接管时核实。
- Verification: `bash hooks/test-write-entry`及 Step 1 的实际 Git 断言，核对会话列表和新旧记录。
- Rollback: 回退操作指引及对应断言。保持显式命令和宿主事件边界。
- Status: done

### Step 3 — 验证五个宿主与发版前置条件

- Goal: 核对各宿主实际共享入口，形成回归证据。
- Dependencies: Step 1、2 完成。
- Files: `reference/host-checks.md`、本 Plan。发布按仓库 `RELEASE.md` 在修复合入后执行。
- Implementation checklist:
  - [x] 执行定向、Windows 和仓库三平台验证，检查格式。
  - [x] 分别记录五个宿主的入口结果、测试方式和可观测限制。
  - [x] 用户已验收。在同一 PR 提交任务归档，合并后按 RELEASE.md 准备发布。
- Acceptance: A4。修复已合入且达到发布校验前置条件。
- Verification: `git diff --check`、`bash hooks/repository-check .`、Skill 校验、五宿主入口验证、GitHub Hooks。
- Rollback: 修复进入主线前不准备发版。如果发布相关基线检查失败，停在准备步骤。
- Status: done

## Checkpoints

- 起点对照：已释放后外部快进应从 `stale` 到 `unknown`。持有时快进并最后释放应为 `released`。
- 修复对照：仅改路径且其他身份完全一致应为 `released`。对照改变 HEAD、记录不可信、原目录仍存在和持有者未退出的情况。
- 会话对照：TaskFlow 写入口在暂停后重新登记原会话，其他会话留下时继续显示占用。

## Verification / Review

- 2026-12-02 Step 3: 用户同意验收 PR #164。代码候选三平台 CI 与五宿主入口验证已通过，同一 PR 提交归档。

- 2026-12-02 Step 3: 候选 fb4eb2f 的 Ubuntu、macOS、Windows 冒烟全部通过。仓库检查和五宿主入口验证已完成，等待用户验收。[Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/46863921067)

- 2026-12-02 Step 3: 五 Agent 配置入口夹具通过，提交候选进行三平台 Hooks 验证。

- 2026-12-02 Step 2: Windows 恢复写入通过。隔离旧工作树被自动跳过，经显式确认后接管，释放后获得可信状态。

- 2026-12-02 Step 1: Windows Git Bash 定向回归先红后绿。纯路径移动后复用同一 GitDir，读取状态无需改账本。原位置仍存在、外部 HEAD 变化和其他持有者继续阻止自动接管。

- 2026-12-02 Step 1: 用户批准 v1，先以真实 Git 复现路径迁移失败，再改共享判断。

- 2026-12-02：Digdig 只读核对显示已归档、Git 干净、0 个登记持有者与 `trusted=no`。隔离 Git 在受管理和外部快进、移动场景复现不同状态。现阶段只记录基线观察。
- 2026-12-02：新增真实 Git 回归在修复前失败于 `same-worktree move lost trusted release`。Windows Git Bash 的所有权测试通过了多会话、遗留占用、HEAD 变更原因与未知记录检查。
- 2026-12-02：五个 SessionStart 配置分支逐一运行了夹具，并通过共享入口释放。完整宿主会话覆盖范围见验证记录。
- host-coverage/claude-code: verified | reference/host-checks.md
- host-coverage/codex: verified | reference/host-checks.md
- host-coverage/codebuddy: verified | reference/host-checks.md
- host-coverage/dsh: verified | reference/host-checks.md
- host-coverage/trae: verified | reference/host-checks.md

- 2026-12-02：再次只读核对 Digdig 原工作树，Git reflog 记录了从任务分支切换到同一提交的 detached HEAD。候选返回 `stale` 和 `reason=worktree-identity-changed`，与身份变更一致。

## Change Log

- 2026-12-02：建立 v1，写入三项用户决定和已复现的源行为。

## Follow-ups

- 工作树部署及真实宿主覆盖范围将按实测记录。

## Version History

- v1 — planning.
