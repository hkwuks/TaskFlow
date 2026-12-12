# Plan — 阶段工具选择和贡献引用

> Task version: v1
> Status: completed

## Spec Pointers

- §Interfaces, Data Flow, and Contracts，§Validation and Error Semantics，§Invariants and Compatibility。见 `spec.md`。

## Reference Pointers

- `hooks/task` 的 Unaided 与批准分支，`hooks/capability-valid` 的释放证据核验，以及 `hooks/capability-contribution` 的贡献和章节检查。
- 脱敏故障序列见 `prd.md#Background / Confirmed Facts`。

## Related Tasks

- TF-20261121-1cee4b，已交付作用于单次调用和真实产物的能力归因。此任务补足未选择时的事实记录和提早检查。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: root cause investigation；outcome: succeeded；incorporated: 把类别放行和错误引用分成两个可独立复现的故障并据此制定验收条件。
- [Spec] Declared `agent-skills:api-and-interface-design` — purpose: 定义两个 CLI 接口；outcome: succeeded；incorporated: 明确核对来源与排除结果的契约，复用原审批贡献校验。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 安排实现依赖；outcome: succeeded；incorporated: 先加核对回归再改释放逻辑，最后独立检查宿主入口。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 设计失败可复现的回归；outcome: succeeded；incorporated: 用类别空放行和自由格式贡献两个已有故障做前后对照。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 从两个最小复现分别推导开写核对与提前验证贡献的要求。
- [Spec] `agent-skills:api-and-interface-design` | spec.md#Interfaces, Data Flow, and Contracts | 把核对来源及两种结果定义为命令输入，为预检和审批保留一套贡献规则。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Reproduce and enforce stage selection | 把失败回放、核对落盘与审批读取安排成一个可独立验证的交付步骤。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — Exercise the five supported hosts | 用同一组反例与可通过用例观察各入口的实际结果，保留修改前的失败记录。

## Preconditions

- 隔离工作树基线为已验证的远端 main。按计划批准后开始改实现。
- 当前案例只用脱敏场景。已有文档的校验可以只读进行。

## Plan Review

- Verdict: sound
- Coverage: 四阶段候选判断、两个合法 Unaided 路径、已选冲突及提前贡献检查均有对应步骤。
- Verifiability: 单独断言命令退出码和记录，再通过预检和批准消费记录。最后检查五个适配入口。
- Layer ownership: Agent 做语义匹配，TaskFlow 锁保护阶段记录，共用校验器检查产物格式和位置。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-12 11:39 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: befb9319353dc48e79445a410e39b8a1ef46512a

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 用 Claude Code 事件样例验证已选用的调用，并核对共用 CLI 规则和技能指引。
- host-coverage/codex: Step 3 | 走 Windows 启动器与 Codex payload，回放原 Plan 误用 Unaided 和贡献格式错误。
- host-coverage/codebuddy: Step 3 | 回放 CodeBuddy Hook 事件并核对共用候选规则。
- host-coverage/dsh: Step 3 | 用 dsh 事件验证可观察能力，另核对不可观察路径的显式登记。
- host-coverage/trae: Step 3 | 验证 Trae 说明和共用工具路径，使用显式登记覆盖无法观察的调用。

## Steps

### Step 1 — Reproduce and enforce stage selection

- Goal: 四阶段在写入前可区分真正的 Unaided 决策和仅填写概念类别。
- Dependencies: 经批准的 v1。
- Implementation checklist:
  - [x] 写出原故障的回归测试并在修改前取证。
  - [x] 在锁内验证核对来源、候选结果和现存选择，复用阶段释放记录对待批准版本核对。
  - [x] 修订无工具时的提示，避免引导 Agent 仅提交类别。
- Acceptance: 四阶段只交类别失败，无候选和逐项排除成功。真正使用适合能力可继续。
- Verification: 断言退出码、重复调用与冲突情况下的记录，以及批准对无证据旧待批记录的提示。
- Rollback: 回退共用入口与提示修改。
- Status: done

### Step 2 — Check contributions before requesting approval

- Goal: 让 Agent 看到正确格式，并立即验证产物贡献。
- Dependencies: Step 1 的阶段记录约束。
- Implementation checklist:
  - [x] 增加只读入口并复用审批贡献校验。
  - [x] 提供包含阶段、登记能力、合法位置和具体贡献的写法。
- Acceptance: 自由格式、错能力、缺章节或空内容提前失败，正确的贡献可继续。
- Verification: 同一组贡献对预检和审批的断言一致，并核对预检不改变 Plan 与阶段记录。
- Rollback: 回退新增入口和使用说明。
- Status: done

### Step 3 — Exercise the five supported hosts

- Goal: 验证共用修复和各宿主入口约束。
- Dependencies: Step 1 与 Step 2。
- Implementation checklist:
  - [x] 按上面的五宿主清单运行仓库已有或定向回归。
  - [x] 验证失败消息给出可执行的补救步骤，复核发布说明外的项目使用说明。
- Acceptance: 记录每个宿主所用的入口和可复查证据。
- Verification: 先跑定向脚本，再跑仓库适用的回归测试并区分事件回放和真实宿主 UI。
- Rollback: 回退测试及说明更新。
- Status: done

## Checkpoints

- v1 验收提交覆盖任务文档、共享 Hook、入口指引和回归用例。

## Verification / Review

- 定向回归通过。四阶段各自拒绝只有类别的申请。无候选和逐项排除可以登记，已有选择、调用进行中和成功调用会阻止相冲突的 Unaided 决策。
- Skill 管理任务复现使用脱敏用例。自由格式、能力名不匹配、章节缺失、跨版本和无贡献记录在提交审批前即可发现。用实际章节的行通过预检和批准。旧待批类别记录须补核对，已批准阶段的历史记录保留。
- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

## Pull Request

- Summary → 说明四阶段候选核对、受支持的 Unaided 路径和审批前的引用预检。
- TaskFlow traceability → 本任务 `TF-20261212-dac616`，修复范围为共享 Hook、五宿主指引与回归用例。目标是 `hkwuks/TaskFlow` 的 `main`，建分支基线为 `2a88bdc`。
- Verification → `git diff --check`、完整 Windows smoke、五宿主事件回放及阶段贡献、版本继承和研究流程的定向验证通过。草稿 PR 首轮 Ubuntu smoke 暴露了恢复用例仍允许把已有调用改为 Unaided 的旧断言。恢复与已有调用冲突两个用例已更新并本地通过。下一轮 Ubuntu 通过恢复用例，并查出技能指南漏写 Unaided 的 Plan 行格式提示。已补回提示，保留对产物参考的链接。
- Review boundaries → 范围限于本任务及上述文件。用脱敏用例回放宿主事件。额外在 Windows 尝试运行 POSIX smoke 时，隔离目录中的 Bash 缺少共享库而停止。CI 在 Ubuntu 和 macOS 运行 POSIX smoke。
- 合并 v1.3.6 后，[Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/48949935833) 在 2ea88b5 通过。Ubuntu、macOS 和 Windows 冒烟、场景评估及 Todo 合并检查均通过。Todo 冲突按 ID 合并，核对了本任务和已归档的工作树任务两条原记录。

## Change Log

- v1 增加四阶段候选核对和只读贡献预检。记录保留任务版本归属，五宿主共用。

## Follow-ups

无。

## Version History

- v1 — planning.
