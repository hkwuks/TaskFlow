# Plan — 工作树复用时明确告知用户

> Task version: v1
> Status: completed

No spec required — small, self-contained task.

## Reference Pointers

- `hooks/start-worktree` 自动选择已释放工作树。
- `hooks/reuse-worktree` 成功交接的结果，`hooks/task-workspace` 负责原任务接续。
- `skills/taskflow/SKILL.md` 和 `skills/taskflow/references/runtime.md` 记录 Agent 入口。

## Related Tasks

- TF-20261203-cd3970 和 TF-20261202-a2ffc4 已归档，本任务补充用户可见告知。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — purpose: 分解要求；outcome: succeeded；incorporated: 区分复用成功、新建、失败和原任务接续。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 拆解依赖；outcome: succeeded；incorporated: 先落实交接结果，再接入用户告知，最后验证。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 设计回归；outcome: succeeded；incorporated: 设计复用成功、新建和失败的正反例。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Acceptance Criteria | 将通知拆为成功、失败和原任务接续的可检查结果。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 明确交接结果 | 将交接结果、用户告知和回归拆成有依赖的步骤。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — 验证交接和宿主入口 | 设计复用成功、新建、失败的差异断言。

## Preconditions

- 独立工作树 `C:/Users/hk/.codex/worktrees/2026-12-13-worktree-reuse-notice/TaskFlow`，分支 `fix/2026-12-13-worktree-reuse-notice`，基于核实的 `main` 提交 `eed3849a461050d3513e130cfee0f7da60dbd2f8`。
- 已读取 `CONTRIBUTING.md`、`CODE_STYLE.md` 和任务路由。改动属于插件行为层。
- 用户同意复用成功后告知路径与分支，覆盖自动复用、显式交接和原任务接续。

## Plan Review

- Verdict: sound
- Coverage: 三项验收分别由 Step 1、Step 2 和 Step 3 覆盖，包含自动复用、显式交接和原任务接续。
- Verifiability: Git 夹具验证输出和负例，逐个核验五宿主入口并记录真实聊天显示的实测范围。
- Layer ownership: 共享脚本输出真实结果，TaskFlow Skill 指示 Agent 向用户转告。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-13 16:07 +0800
- Approved version: v1
- Approved scope: PRD / Plan
- Approved repository checks: 12ff68f99f0297962c1c98a4a28cddb2a602aed6

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 核对共享 Skill 与入口，执行已有宿主夹具并记录结果。
- host-coverage/codex: Step 3 | 核对 Skill、Action 结果接续及宿主夹具，区分真实聊天与模拟。
- host-coverage/codebuddy: Step 3 | 核对共享 Skill 与入口，执行已有宿主夹具并记录结果。
- host-coverage/dsh: Step 3 | 核对共享 Skill 与入口，执行已有宿主夹具并记录结果。
- host-coverage/trae: Step 3 | 核对共享 Skill 与入口，执行已有宿主夹具并记录结果。

## Steps

### Step 1 — 明确交接结果

- Goal: 区分自动复用、显式交接及新建结果。
- Dependencies: 用户确认范围并批准 v1。
- Files: `hooks/start-worktree`、`hooks/reuse-worktree`、必要的调用方。
- Implementation checklist:
  - [x] 追踪现有输出消费者并设计准确的状态，确认 Codex Action 在原聊天 status 接续时保留或核实复用来源。
  - [x] 交接成功后输出路径与分支，保持锁、分支及失败语义。
- Acceptance: 成功复用才报告复用，新建及失败不误报。
- Verification: 现有 Git 交接夹具正反例。
- Rollback: 撤回本步骤改动。
- Status: done

### Step 2 — 接入聊天告知

- Goal: Agent 将选定的工作区结果转告用户。
- Dependencies: Step 1。
- Files: `skills/taskflow/SKILL.md`、必要的宿主指引。
- Implementation checklist:
  - [x] 为自动选择、显式交接和原任务接续写出准确的用户可见告知。
  - [x] 核对五宿主公共入口和可观察能力。
- Acceptance: 路径和分支准确，区分复用、新建和接续。
- Verification: 五宿主入口核对及相关既有检查。
- Rollback: 撤回本步骤改动。
- Status: done

### Step 3 — 验证交接和宿主入口

- Goal: 验证成功、失败和原任务接续场景。
- Dependencies: Step 1 和 Step 2。
- Files: `hooks/test-reuse-worktree`、相关既有夹具。
- Implementation checklist:
  - [x] 为复用、新建、失败及接续增补有针对性的断言。
  - [x] 运行针对性检查、Skill 校验和 `git diff --check`。
- Acceptance: 正反例结果准确，五宿主入口检查有证据。
- Verification: 回放隔离仓库真实交接并记录五宿主结果。
- Rollback: 撤回本步骤新增断言。
- Status: done

## Checkpoints

- 完成后记录验证与用户验收，再按 TaskFlow 流程归档。

## Verification / Review

- PR #174 的 Hooks 运行 https://github.com/hkwuks/TaskFlow/actions/runs/49087109675 在 49356f06587c6624ab7524e12e7a11b3fbb97ae0 上通过 Ubuntu、macOS、Windows 和 Todo 审计。用户同意合并并发布。

- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

- 2026-12-13 Step 3: Windows Git Bash 的复用、Action 三目录、新建、来源未知、失败、恢复、继续和宿主夹具通过。

- 2026-12-13 Step 2: 共享 Skill 指示五宿主向用户转告，Action 及原任务接续均给出准确工作区。

- 2026-12-13 Step 1: 共享结果在交接成功后标识 reused，新建标识 created，Action 按工作树和分支读取已验证记录。

- Windows Git Bash：test-reuse-worktree、test-codex-worktree-action --integration、test-write-entry、test-host-parity 和 Skill 格式检查通过。五宿主结果和真实聊天限制见 reference/host-validation.md。

## Pull Request

- 模板 `.github/pull_request_template.md` 的 Summary 说明交接输出可能未被告知、现在如何区分复用与新建。
- TaskFlow traceability 对应任务 TF-20261213-acebb0、当前任务目录、共享工作树脚本与 Skill、`hkwuks/TaskFlow:main`。
- Verification 列出 Git Bash 复用、Action、新建、原任务接续和宿主夹具、Skill 校验与 `git diff --check`。Hooks CI 在 PR 创建后核实。
- Review boundaries 核对保密、无关文件、目标主仓及基线，说明真实五宿主聊天尚未逐一验收。当前任务等待用户验收并归档。

## Change Log

- v1 用户确认推荐的通知内容、时机和覆盖范围。

## Follow-ups

- 真实五宿主聊天显示尚未实测，详见宿主验证记录。

## Version History

- v1 — planning.
