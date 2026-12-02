# Plan — 升版时逐项核对有效设计
> Task version: v2
> Status: completed

## Spec Pointers

- `spec.md` 和 `prd.md` 的验收。

## Reference Pointers

- `TaskFlowDocs/repository-docs/index.md`、`CONTRIBUTING.md`、`CODE_STYLE.md`、`skills/taskflow/SKILL.md`。
- `hooks/version`、`hooks/task`、现有版本或工件参考和冒烟用例。

## Related Tasks

- 当前 Todo TF-20261111-257dbf。
- 仓库规则声明和完成证据见 PR #158，旧版机械保留见 old/v1。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 对照真实案例，确认当前工作流遗漏和替代方案。
- [Spec] Declared `agent-skills:spec-driven-development` — 明确该层输入、输出及错误语义。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 按依赖拆成三步及验收。
- [Test] Unaided — none applied; considered: testing strategy.

## Preconditions

- 用户已经批准本版计划，批准项见下方记录。
- 当前分支源于已核对的远端 main。如开始编码前 main 包含相关规则改动，先同步并按仓库规定核对五宿主要求。

## Plan Review

- Verdict: sound
- Coverage: 所有要求和验收分配给下方三个步骤和合成案例。
- Verifiability: 通过真实命令检查拒绝与成功路径，基于独立夹具和已知证据，验证前后读回产物。
- Layer ownership: 升版命令保存旧版清单，Plan 保存去向和可复核理由，批准命令只机械核对结构。Agent 与用户核实语义和范围。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-02 11:14 +0800
- Approved version: v2
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 9c3a8afa174e1aef582e1602240cf8d710a5d8ab

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 在该宿主用候选 TaskFlow 的版本和批准入口走一轮，记录可验证的提醒与状态。
- host-coverage/codex: Step 3 | 核对该宿主的已出厂入口能执行共同的版本和批准 CLI，记录模拟与实测的区分。
- host-coverage/codebuddy: Step 3 | 检查已接线的 TaskFlow 入口，在适用的隔离夹具核实共享版本检查。
- host-coverage/dsh: Step 3 | 检查 dsh 挂载的 TaskFlow skill 和命令，验证共同脚本可被通过其入口调用。
- host-coverage/trae: Step 3 | 核对 Trae 文档和 Windows 执行路径，验证共同脚本与手动路径。

## Steps

### Step 1 — 冻结旧事项并写清对照规则

- Goal: 升版时保留旧版要求、约束、验收和已完成计划步骤的可查来源。
- Dependencies: 用户批准 v2。
- Files: hooks/version、版本参考和独立测试夹具。
- Implementation checklist:
  - [x] 在升版改变根正文之前，从旧版提取可定位事项和已完成步骤状态，保留来源版本、文档位置和对应凭据。
  - [x] 允许主代理从旧正文补录关键的未结构化事项。给出保留、修改、延期、废止以及整体变向的记录格式。
- Acceptance: 相同旧版产生可稳定核对的清单，根正文与历史归档保持现行行为。
- Verification: 使用包含三个文档、一个已完成步骤和一条未结构化约束的隔离任务，比较升版前后产物。
- Rollback: 回退清单生成，保留已有归档和审批记录。
- Status: done

### Step 2 — 在实际批准入口核查遗漏

- Goal: 让审批能定位漏掉、错误指向或未说明退出原因的前版事项。
- Dependencies: Step 1 提供绑定到旧版本的来源。
- Files: hooks/task、共用检查器及工件参考。
- Implementation checklist:
  - [x] 核对覆盖、目标位置、延期条件和废止原因。旧版链接本身不能当作新版正文。
  - [x] 对已完成条目区分沿用旧证据和使用新输入重跑。记录新的明确决策，由评审判断语义。
- Acceptance: 沙箱内真实 task approve 拒绝遗漏、旧链接替代和无理由废止；完整调整或有清楚范围的变向能批准。
- Verification: 比对失败前后的 Plan 审批字段、源快照以及成功批准的版本。
- Rollback: 回退升级审批的新增检查，保留普通批准行为。
- Status: done

### Step 3 — 重放 GoGo 版本变更并核对宿主

- Goal: 用具体案例确认升版后只执行新 Plan 也能看到完整承诺。
- Dependencies: Step 2 的通过和拒绝入口。
- Files: 合成 GoGo 夹具、各宿主共享说明和验证证据。
- Implementation checklist:
  - [x] 在用例中把组队提升为阶段一，同时保留独立首派、权限和失败修订，保留旧实验回执。
  - [x] 逐宿主确认能调用同一个版本及批准检查入口，分开记录真实宿主和合成验证。
- Acceptance: 优先级可以改变，未交代的旧项会被发现。五宿主结果均有证据或限制说明。
- Verification: 定向回归、三系统冒烟和跨宿主记录。
- Rollback: 回退夹具和新规则说明，保留任务历史。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-02 Step 3: PR #160 修复提交 9901f90 在 Ubuntu、macOS 和 Windows 全部通过。隔离回归的 v1、v2 批准以 Unaided 记录，均通过。用户确认四项按验证结果分别合并。[CI](https://github.com/hkwuks/TaskFlow/actions/runs/46835025336)

- PR #160 第一轮 Ubuntu、Windows 通过。macOS 自带 awk 拒绝 printf 参数中的无括号条件表达式。在原表达式外加括号，保留回归并重新跑三平台。

- 2026-12-02 Step 3: GoGo 合成案例及五宿主启动器复核通过。运行 hooks/smoke-test-windows.ps1，完整套件退出 0，末项记录 WINDOWS OPEN STDIN PASSED in 122s。完整三平台结果见本节 CI 记录。

- 2026-12-02 Step 2: 真实批准拒绝未对照、缺项、错误目标和无理由废止。逐项映射后获批，换方向的结构也通过检查。

- 2026-12-02 Step 1: 在 GoGo 合成任务升 v2 检查来源清单与 v1 Plan 字节一致，内容包括首派、权限、附件、步骤既有状态和验收。

- `test-version-inheritance` 定向回归通过。升版前的独立首派、权限与附件、失败修订、旧回执都进入清单。把组队放到 Step 1 后，真实批准拒绝仅贴旧版链接、遗漏、指错新版位置、无理由废止和跳过未批准的继承，逐项映射后批准 v2。另验整体换方向的记录格式。
- 五个 Agent 的配置和启动器已通过合成事件复核，详见 `reference/host-checks.md`。

- host-coverage/claude-code: verified | reference/host-checks.md
- host-coverage/codex: verified | reference/host-checks.md
- host-coverage/codebuddy: verified | reference/host-checks.md
- host-coverage/dsh: verified | reference/host-checks.md
- host-coverage/trae: verified | reference/host-checks.md

## Change Log

- 2026-12-02：根据用户确认的两个修复方向维护原 Todo 并形成当前计划。

## Follow-ups

- 五宿主的实际会话覆盖限制见 reference/host-checks.md。

## Version History

- v2 — implemented, verification in progress.
- v1 — archived under old/v1.


## Pull request

- Summary: 逐条继承仍有效的任务义务，拒绝需求遗漏或缺少去向的升版批准。
- TaskFlow traceability: 当前 v2 任务目录、版本与批准入口、回归和文档，目标 hkwuks/TaskFlow 的 main。
- Verification: 记录定向、Windows、五宿主覆盖、差异检查和 GitHub 三平台结果。
- Review boundaries: 独立提交版本继承 v2，按实际已观测事件报告真实宿主覆盖。
