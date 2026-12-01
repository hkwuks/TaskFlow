# Plan — 长期研究的分阶段执行、父子任务协调与自动化派发
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

- `CONTRIBUTING.md`、`CODE_STYLE.md`、`ROADMAP.md`。基线 main 与 origin/main 均为 8ffe7ec。工作树复用已释放的 2026-12-01-write-entry，当前分支为 feature/2026-12-01-recurring-tasks。
- `skills/taskflow/SKILL.md` 的 Existing-task-first selection、`skills/taskflow/references/artifacts.md` 的 Related Tasks、`hooks/task-workspace`、`hooks/worktree-owner` 和 `hooks/ledger-lock`。

## Related Tasks

- Related: `TaskFlowDocs/achieved/2026-10-08-task-open-and-continuation/`（已交付父子任务关系），以及 `TaskFlowDocs/achieved/2026-11-19-multi-todo/`（多个 Todo 的独立验收）。

## Related Todos

- Primary Todo accepted: yes
- TF-20261008-ca2fce 为唯一主 Todo。以 PRD A1–A4 验收，三个阶段分别记录进度，再由用户验收总目标。
- TF-20261008-73facd 已并入上面的归档任务，作为既有能力引用。自动派发纳入本任务第三阶段，在本地待办及仓库当前公开的未关闭 Issue 中未发现另一条对应记录。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — purpose: 明确用户验收边界；outcome: 确定检查点字段、补数和父任务验收责任；incorporated: PRD A1–A4。
- [Spec] Declared `agent-skills:spec-driven-development` — purpose: 定义执行边界；outcome: 确定单一写入位置与外部触发协议；incorporated: Spec 的数据流和不变量。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 排定交付顺序；outcome: 先验证可共享记录，再验证读取与派发；incorporated: 三个步骤的依赖和验收。

- [Test] Unaided — considered: testing strategy；用临时 Git 仓库、并发会话和重复投递验证运行协议。

## Preconditions

- 本轮已确认跨工作区共享的字段、父任务负责人按需判断和补数策略。研究样例只用合成数据，执行位置固定。
- 所有产品改动留在本任务工作树。计划经用户批准后开始实施。

## Plan Review

- Verdict: sound
- Coverage: Step 1 验证 A1、A2 的可恢复记录和补数语义；Step 2 验证 A3 的只读汇总；Step 1 和 Step 3 共同验证 A4 的并发与失效恢复。
- Verifiability: 在第二个检出读回样例，按观察窗口检查记录条数和待补日期。并发与中断测试保留旧领取者并复写一次，以验证它已失去写入权。比较父子文档和占用前后差异能发现汇总产生的副作用。
- Layer ownership: 研究脚本拥有原始数据，TaskFlow 拥有执行检查点和领取记录，外部工具拥有触发日程，父任务验收归负责人。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-01 15:46 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan

## Steps

### Step 1 — 手动运行与跨会话检查点

- Goal: 同一任务按窗口记录结果、补缺口或继续等待，换会话可接续。
- Dependencies: 当前批准的任务、版本及工作树身份；PRD A1、A2、A4 的本地写入约束。
- Files: `hooks/` 中的按轮操作和针对性测试、`skills/taskflow/` 中的续跑说明。
- Implementation checklist:
  - [x] 提供按轮领取、保存部分或完整结果、查询与恢复入口，记录已核实区间及仍待补区间。
  - [x] 复用现有归属验证，确保同一窗口的部分记录可以追加补齐、相同结果重试可辨认、冲突不会覆盖。
  - [x] 用合成样例验证换会话、同步到另一检出、连续无信号、先补旧数据且继续处理新数据。
- Acceptance: PRD A1、A2；遗留本地领取和实际数据缺口可分别定位。
- Verification: 用两个会话执行同一研究，先记录缺数的一周，再重复提交、补齐并从另一检出读取；比较窗口数量、内容及待补日期。
- Rollback: 独立提交阶段一的产品改动，可回退该提交并保留研究记录。
- Status: done

### Step 2 — 父任务按需汇总

- Goal: 父任务负责人读取各项研究的进展和缺口，决定是否达到总目标。
- Dependencies: Step 1 的持久化记录及现有 Related Tasks 关系。
- Files: `hooks/` 的只读查询及测试、`skills/taskflow/references/artifacts.md`。
- Implementation checklist:
  - [x] 按已登记的关系和版本读取活跃、已归档的子任务；对缺失或有歧义的来源逐项报告。
  - [x] 展示每项最新观察、待补区间及证据，验证汇总前后父子任务文档和工作树占用一致。
- Acceptance: PRD A3；周观察和月底核账独立显示，父任务验收仍由负责人决定。
- Verification: 创建两项合成研究，分别处于检查点和期末；再移走一项来源，验证其余结果仍可读。
- Rollback: 可单独撤回汇总命令，阶段一的记录仍可用。
- Status: done

### Step 3 — 外部自动化派发

- Goal: 调度器按已批准的精确任务和窗口触发，意外中断与重复投递均可恢复。
- Dependencies: Step 1 的执行身份和恢复协议；用 Step 2 检查相同结果能否从父任务看到。
- Files: `hooks/` 的非交互派发入口与集成测试、`skills/taskflow/` 的派发示例。
- Implementation checklist:
  - [x] 接收 Todo、预期版本和观察窗口，沿用手动执行规则，返回已完成、被占用、待补或可执行状态。
  - [x] 验证并发投递、中断后恢复、旧执行者迟到、已归档、错误 Todo 及过时版本。
  - [x] 提供宿主无关的调用示例，并说明绑定到单一执行位置及由用户开启日程的条件。
- Acceptance: PRD A4；两种触发竞争时只产生一份结果，部分失败可恢复，父任务看到同一份检查点。
- Verification: 同时启动手动和模拟定时调用，中断其中一个并重投；检查结果条数、剩余缺口、父任务汇总和拒绝写入的退出状态。
- Rollback: 可撤回派发入口，手动执行和父任务汇总仍可用。
- Status: done

## Checkpoints

- `2238856` 实现手动执行、按区间保存与补录。运行 `bash hooks/test-recurring-tasks <临时路径> manual`。
- `d586b74` 实现父任务按需汇总。运行同一测试的 `parent` 模式。
- `d98c432` 实现第三阶段。测试的 `all` 模式验证手动与外部派发并发，并接入仓库的 Bash 和 Windows 冒烟测试。

## Verification / Review

### PR 提交

2026-12-01，[PR #156](https://github.com/hkwuks/TaskFlow/pull/156) 的提交 `cc0bf89` 通过 [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/46610583868)。Ubuntu、macOS、Windows 冒烟测试、评测、CI 复用测试与 Todo 合并审计均成功，发布检查按路径规则跳过。用户确认在三平台检查通过后验收三个阶段，将主 Todo 归档并转为正式评审。

按 `.github/pull_request_template.md` 填写英文 PR。Summary 描述按窗口续跑、父任务汇总及定时派发。TaskFlow traceability 给出本任务路径、hooks 与 skill 范围、源分支和目标。GitHub 确认 `hkwuks/TaskFlow` 为主仓，默认分支为 `main`，有写权限。提交前远端 main 与本地基线均为 `8ffe7ec`。Verification 列出下方的本机与 Skill 验证和差异检查，远端 Hooks 结果由 PR 触发后回填。Review boundaries 对应已核对的改动路径、合成测试数据、单一执行工作树约束及真实日程的启用条件。

- 2026-12-01 Step 3: 手动与定时并发、崩溃接管、迟到写入、重复投递及失效目标均通过。含中文空格路径的 Windows 启动器独立复验通过。

- 2026-12-01 Step 2: 父任务夹具通过，验证归档、缺失和多副本子任务，文档和工作树占用保持一致。

- 2026-12-01 Step 1: Git Bash 手动夹具通过；缺口补齐、同结果重试和第二检出读回均符合预期。

用 60 组可复现日期集合与 Python datetime 独立比对，含闰年、世纪年和跨年区间，结果全部一致。Skill 校验及 Bash 语法检查通过。Codex 定时提示的接法依据官方文档和当前宿主工具接口，集成测试实际调用派发命令。用户研究会话的真实日程由该任务的负责人启用。

Windows 全量冒烟测试以退出码 0 完成，打开标准输入的回归用例耗时 135 秒。新增用例也通过 `run-hook.cmd test-recurring-tasks` 在含中文与空格的临时路径独立验证。

## Change Log
- 2026-12-01 reopen — retrieved achieved task `2026-12-01-recurring-tasks` for new work; re-approval required before core changes

- 2026-12-01 PR #156 首轮 Ubuntu CI 的 hooks 清单一致性检查失败。已补齐 `hooks/README.md` 和 `skills/taskflow/references/runtime.md` 的实际文件名并复核目录清单。

- 2026-12-01 整合原长期任务 Todo，按用户确认的三项规则编制 v1。
- 2026-12-01 按用户追问补充 Codex 原会话定时执行示例。调度和窗口领取沿用已批准的第三阶段范围。

## Follow-ups

如需多个独立执行节点同时写入，再单独设计协调机制。

## Version History

- v1 — planning.

## Todo Record

Moved verbatim from the TODO entry by `hooks/archive`, grouped by the field each block followed.

### `- Notes:`

- 2026-12-01 用户将三项工作归入本条。父子任务规则沿用已归档的 TF-20261008-73facd。自动化派发作为本条的后续阶段。
