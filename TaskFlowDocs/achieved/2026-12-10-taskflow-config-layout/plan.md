# Plan — 将 TaskFlow 项目声明迁到 .taskflow/projects
> Task version: v1
> Status: completed

No spec required — 当前配置和历史核实的合同已在 PRD 中定义，改动集中在共享解析器与归档调用。

## Reference Pointers

- `hooks/project-scope`：当前配置入口、历史 Git 提交核实和物理工作树绑定。
- `hooks/worktree-archive` 和 `hooks/reuse-worktree`：归档候选与交接的实际入口。
- `hooks/test-project-scope`、`hooks/test-project-workspace` 和 `hooks/test-host-parity`：现有项目和宿主回归。

## Related Tasks

- `TF-20261210-02014b` 已归档，v1.3.3 建立了项目归属和工作树交接。本次延续其项目归属合同并调整配置布局。

## Skills / Tools Used

- [PRD] Unaided — no capability applied to this phase; considered: requirements elicitation
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 把当前迁移和历史保留拆成两条独立可验收的路径，再覆盖文档与宿主。
- [Test] Declared `agent-skills:test-driven-development` — 先写三种配置状态与历史交接夹具，用失败结果区分错误路径。

## Capability Contributions

- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 先打通当前项目选择，再沿归档入口验证历史归属，最后同步用户文档和宿主验收。
- [Test] `agent-skills:test-driven-development` | plan.md#Test Design | 用真实 Git 仓库构造新旧配置和旧归档。首先验证当前失败，再验证迁移前后及历史读取的结果。

## Preconditions

- [x] 从已释放的归档工作树执行受管理交接。创建分支前核实远端 `main` 为 `c301af02c59e73e257c3e1266e50374cddf6a054`。
- [x] 工作树为 `.worktrees/2026-12-10-taskflow-config-layout`。分支为 `fix/2026-12-10-taskflow-config-layout`。
- [x] 已核对 TaskFlow 项目归属、相关仓库规则和现有测试入口。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 确认 Claude Code 配置进入共享项目解析，运行对应事件夹具。
- host-coverage/codex: Step 3 | 确认 Codex 配置和 Windows 启动路径进入共享解析，运行对应夹具。
- host-coverage/codebuddy: Step 3 | 确认 CodeBuddy 配置进入共享项目解析，运行对应事件夹具。
- host-coverage/dsh: Step 3 | 确认 dsh 启动和事件映射进入共享项目解析，运行对应夹具。
- host-coverage/trae: Step 3 | 确认 Trae 启动和事件映射进入共享项目解析，运行对应夹具。

## Plan Review

- Verdict: sound
- Coverage: Step 1 覆盖 A1 和 A2，Step 2 覆盖 A3，Step 3 覆盖 A4。
- Verifiability: 可用两个项目同名 Todo、只含旧声明的工作区和含旧声明的已提交归档验证所有路由。核对失败输出、工作区写入位置、候选归属和交接快照。
- Layer ownership: 当前配置由共享解析器处理，历史证据由 Git 提交及现有占用记录核实。测试保留基线、占用和归属断言，迁移提示由当前入口负责。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-10 14:34 +0800
- Approved version: v1
- Approved scope: PRD / Plan
- Approved repository checks: 599a98fb86caa3434b538fd6caa5ea08d7c5e628

## Steps

先验证当前工作区的迁移，再验证旧归档的历史归属。两条路径各自完成后，同步用户文档与五宿主验证。

### Step 1 — 迁移当前项目声明入口

- Goal: 当前入口只读取 `.taskflow/projects`，明确区分旧文件和未配置项目。
- Dependencies: 用户批准 v1。
- Files: `hooks/project-scope`、`hooks/test-project-scope`。
- Implementation checklist:
  - [x] 增加新配置、仅旧配置、并存配置和路径边界的失败夹具。
  - [x] 接入新路径与迁移诊断，复核解析和首次写入路径。
- Acceptance: A1 和 A2。
- Verification: 运行项目解析夹具和显式工作区入口，核对故障退出时的文件位置。
- Rollback: 回退该步骤的解析和测试提交。
- Status: done

### Step 2 — 保留历史声明的核实与交接

- Goal: 用同一提交的声明和 Git 目录核实历史项目，保留现有工作树交接条件。
- Dependencies: Step 1。
- Files: `hooks/project-scope`、`hooks/worktree-archive`、`hooks/test-project-workspace`、`hooks/test-reuse-worktree`。
- Implementation checklist:
  - [x] 建立旧提交的归档夹具和新基线，验证失败发生在项目归属核实。
  - [x] 连接 Git 对象只读核实到归档发现、显式交接和基线校验。
  - [x] 验证旧历史可读、当前旧文件要求迁移、工作树快照归属可核查。
- Acceptance: A3。
- Verification: 跑项目工作区和归档复用夹具，查同一物理工作树的新分支及保留的旧快照。
- Rollback: 回退历史读取与归档入口调整，保留 Git 历史。
- Status: done

### Step 3 — 更新用户入口并核对五宿主

- Goal: 安装后的五个 Agent 共享新配置语义，双语文档可指导迁移。
- Dependencies: Steps 1 和 2。
- Files: `README.md`、`README.zh-CN.md`、`skills/taskflow/SKILL.md` 及受影响的验证夹具。
- Implementation checklist:
  - [x] 更新双语配置与迁移说明，核对已归档文档继续承载当时的规则。
  - [x] 验证五宿主入口和事件夹具，记录实际覆盖。
  - [x] 提交代码检查点并记录 PR 三平台 CI。
- Acceptance: A4。
- Verification: 运行 `hooks/test-host-parity`、Skill 校验、`git diff --check` 和 PR 三平台 Hooks CI。
- Rollback: 回退文档与对应检查提交。
- Status: done

## Test Design

- 当前路径测试覆盖新目录内的项目声明、空配置目录的根项目回落、旧文件单独存在和双文件并存。
- 历史夹具先提交旧声明与归档，再从包含新声明的基线交接，验证项目归属、基线、释放状态与旧证据快照。
- 路径边界测试沿用实际 Git 根检查，针对特殊手工构造的记录覆盖同名路径、间接文件和错误声明。

## Checkpoints

- 初始 Git 基线为 v1.3.3 的发布提交。计划就绪后记录设计，完成实现和验证后记录代码，等待批准或验收前释放本会话持有。

## Verification / Review

- 2026-12-10 Step 3: 三平台 Hooks 和五宿主入口验证已通过。

- 2026-12-10 Step 2: 完整工作树复用及旧归档交接回归均已通过。

- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

- 2026-12-10 Step 3: Skill 和本地宿主夹具已通过，提交后跟踪三平台 CI。

- 2026-12-10 Step 2: test-project-workspace 已通过。继续完整的工作树复用回归。

- 2026-12-10 Step 1: test-project-scope 通过，核对当前路径及迁移提示。

- 计划检查已沿当前解析器、归档识别与 Git 提交核实入口追踪。实施验证与宿主结果在执行后填写。
- RED：旧实现未选中 `Bench Mark`，也无法在 Alpha 的子目录定位 Todo。新夹具在修复前分别退出 1。
- GREEN：`test-project-scope` 通过，核对两份声明并存、只存在旧声明、目录类型错误和独立 Git 边界。`test-project-workspace` 在最终解析实现上通过，验证旧归档身份、新分支拒绝旧基线、交接失败回滚及正常迁入新基线。
- `test-host-parity`、受影响脚本的 `bash -n`、Skill 校验和 `git diff --check` 通过。完整工作树复用回归通过，核对了恢复路径与原任务证据。

## Change Log

- 2026-12-10 — 记录用户选择的配置目录、旧历史读取范围和 v1.3.4 发布目标。
- 2026-12-10 — 将当前声明与历史 Git 核实分开，按回归结果更新迁移提示和双语文档。

## Follow-ups

- v1.3.4 在迁移改动合并并验证后，按 RELEASE.md 准备独立发布提交。

## Pull request

- User acceptance: 2026-12-10，用户确认验收并合并 PR #167。

- PR: [#167](https://github.com/hkwuks/TaskFlow/pull/167)，草稿。

- TaskFlow traceability: TF-20261210-7d9319 v1。目标为 `hkwuks/TaskFlow` 的 `main`，从 `c301af02c59e73e257c3e1266e50374cddf6a054` 建立补丁工作树。
- Verification: 当前项目解析、真实 Git 历史交接和本地宿主夹具已通过。三平台 Hooks 在提交 85ebd99 上通过。 [CI 记录](https://github.com/hkwuks/TaskFlow/actions/runs/48489639745)

## Version History

- v1 — planning.
