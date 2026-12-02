# Plan — 能力调用证据归属
> Task version: v3
> Status: checking

## Spec Pointers

- `spec.md` — 身份、阶段上下文、旧账本保留和失败语义。

## Reference Pointers

- `TaskFlowDocs/repository-docs/index.md` — 仓库文档路由；`LICENSE` — 项目许可。
- `CONTRIBUTING.md` — 插件行为放在 `hooks/` 或 `skills/`，隔离工作区和实施前批准；`CODE_STYLE.md` — Shell、语言及验证约束。
- `README.md`、`README.zh-CN.md`、`skills/taskflow/references/runtime.md` — 现有宿主和证据机制说明，随行为变更核对。
- `hooks/capability-evidence`、`hooks/capability-gate`、`hooks/task`、`hooks/reuse-worktree` — 记录、消费、审批与交接的实现。

## Related Todos

- Primary Todo accepted: no
- Primary: `TF-20261121-1cee4b` — 能力证据归属；in progress。
- Related: `TF-20261121-8a3c54` — WSL / Windows worktree 诊断；用户要求同一工作区一并处理；已验证，待用户验收。

## Related Tasks

- `TF-20261120-f1d4ab` — 已完成候选发现；本次补充跨环境路径误诊提示，不重开或修改其文档。
- `TF-20261012-c79e31` / `TaskFlowDocs/achieved/2026-10-17-stage-capability-pairing/`：之前有意接受阶段队列错配；本任务调整上游归属及该决定。

## Skills / Tools Used

- [PRD] Unaided — considered: defect investigation。根据真实会话登记、工件和批准代码定位误标边界，按用户确认形成验收。
- [Spec] Unaided — 使用模型自身能力分析设计；considered: architecture and design
- [Plan] Unaided — 使用模型自身能力拆分工作；considered: work breakdown
- [Test] Unaided — 使用模型自身能力设计回归；considered: testing strategy

## Preconditions

- v3 独立工作区 `D:/WorkSpace/Agent/TaskFlow/.worktrees/2026-12-02-stage-capability-review`，分支 `fix/2026-12-02-stage-capability-review`；已核对目标仓库 main。本变更属于插件自身行为。
- 用户选择同时修复跨任务和跨阶段、保留无法归属的旧账本、保留显式 unaided；同意 worktree 问题按提示方式修复。
- 本仓库偏好 CI 覆盖可自动化验证；真实 Claude 宿主验证与合成测试分开报告。

## Plan Review

- Verdict: sound
- Coverage: 保留 v2 的身份绑定、交接及工作树诊断，Step 5–7 覆盖选定调用、贡献定位、当前草稿更正及五宿主。
- Verifiability: 回放资料查找误标为 PRD 的真实形态，分别验证被拒、正常工具和 Unaided 的结果及审批前后的账本。
- Layer ownership: 观察层记录已选调用，批准核对有效归属和产物定位，实际贡献由 Agent 核查。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-02 13:08 +0800
- Approved version: v3
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 24201249806e1718d6d27b744aa065ebc55510e0

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 7 | 核对安装接线及候选启动器的合成选择与归属。
- host-coverage/codex: Step 7 | 通过 Codex 配置的 Windows 入口核对调用捕获及真实批准夹具。
- host-coverage/codebuddy: Step 7 | 核对直接 Bash 入口、工具事件及显式声明回退。
- host-coverage/dsh: Step 7 | 用桥接字段形态核对候选脚本和声明回退。
- host-coverage/trae: Step 7 | 验证当前工作树及手工声明流程，并记录宿主事件是否可观察。

## Steps

### Step 1 — 复现并确定上下文协议

- Goal: 审计调用者、存储格式、宿主事件及交接；写最小失败回归并明确阶段身份生命周期。
- Dependencies: 用户批准。
- Files: 相关 hooks、测试和运行时说明。
- Implementation checklist:
  - [x] 回归跨任务和跨阶段消费，核对版本、声明和未观察调用。
  - [x] 确定上下文命令、数据格式、状态切换、锁和旧账本保留规则。
- Acceptance: 复现问题且协议覆盖任务、版本、阶段和歧义。
- Verification: 对应回归在修复前失败。
- Rollback: 不修改产品行为时撤销测试与方案改动。
- Status: done

### Step 2 — 实施归属和隔离

- Goal: 在证据生产、门禁消费、审批和交接处实施身份约束。
- Dependencies: Step 1。
- Files: hooks、相关宿主接线及测试。
- Implementation checklist:
  - [x] 实施阶段上下文、身份记录和严格核对；保留 unaided / declared。
  - [x] 保留历史账本；覆盖交接、恢复和竞争条件。
- Acceptance: spec 的归属和保留约束均满足。
- Verification: 运行聚焦测试及适用 CI 检查。
- Rollback: 撤销本次代码与文档变更，保留用户账本。
- Status: done

### Step 3 — 文档和审核

- Goal: 更新跨宿主实际行为、用户操作、限制及验收记录。
- Dependencies: Step 2。
- Files: Skill、runtime、README、测试和本任务计划。
- Implementation checklist:
  - [x] 更新文档并审核真实宿主与合成证据的区别。
  - [x] 审查变更、运行适用检查并记录结果及风险。
- Acceptance: 文档与实现一致，结果可复核。
- Verification: 记录测试和未覆盖宿主。
- Rollback: 随产品变更一起撤销。
- Status: done

### Step 4 — 诊断 WSL 与 Windows worktree 路径错配

- Goal: 当 WSL Git 输出明确的 Windows 元数据错配路径时，解释原因并建议在 Windows 使用 Git for Windows 的 Bash。
- Dependencies: v2 批准；不依赖修改能力账本。
- Files: `hooks/repository-check`、`hooks/test-worktree-candidates`、适用文档。
- Implementation checklist:
  - [x] 为已观测的 WSL 路径错配添加精确、只读的诊断，保留一般未知状态。
  - [x] 添加正反例，覆盖实际错配、普通不可访问路径及正常环境。
- Acceptance: 明确解释错配但不改写路径、元数据或声称空闲；不改变正常检查。
- Verification: 聚焦测试及 CI；记录实际 WSL 和 Windows Git 的只读核对结果。
- Rollback: 回滚本 Step 的检查器、测试及文档改动。
- Status: done

### Step 5 — 绑定选定的阶段调用

- Goal: 让同阶段的资料或执行工具保持实际用途。
- Dependencies: v3 获得批准。
- Files: 阶段上下文、事件记录、释放和相应文档。
- Implementation checklist:
- [x] 在实际选择时携带调用身份并验证跨会话及乱序。
- [x] 保留现有无工具方式和各宿主可观察的调用方式。
- Acceptance: 同阶段多次资料调用不会占用选定调用的阶段位置，正向匹配保留。
- Verification: 合成不同身份、同阶段、失败事件和交错配对，再回归 v2。
- Rollback: 回退 v3 的选择扩展，保留已合入的 v2。
- Status: done

### Step 6 — 核对实际贡献并可更正登记

- Goal: 阻止只有工具名或没有产物位置的阶段记录通过批准。
- Dependencies: Step 5 和现有批准入口。
- Files: `task approve`、阶段更正流程、工件和运行时参考。
- Implementation checklist:
- [x] 对观察及声明校验当前版本的有效记录、贡献和产物定位。
- [x] 在原有锁范围内更正待批准阶段，保留旧记录和原因。
- [x] 验证普通辅助操作加 Unaided 可用，且不影响原有批准。
- Acceptance: 实际批准拒绝代码检索的裸 PRD 声明及错误或不存在的产物。可更正并按真实路径批准。
- Verification: 对比原始复现及成功批准输出。读回被拒、已更正、旧版本、其他阶段及并发状态。
- Rollback: 回退 v3 审批约束及新更正入口，保留历史。
- Status: done

### Step 7 — 回归五宿主与研究兜底

- Goal: 两条研究路径及阶段归属在新规则下仍可使用。
- Dependencies: Step 6。
- Files: 定向用例、共用测试、候选 Skill 和宿主验证记录。
- Implementation checklist:
- [x] 以因子挖掘误标的合成案例验证拒绝、改正及成功路径，原文档只作为调查证据。
- [x] 跑资料辅助加 Unaided 与实际阶段贡献两种研究计划。
- [x] 按声明逐一验收五宿主，区分入口、合成事件和真实会话。
- Acceptance: 工具只有实际贡献并定位产物才计阶段，兜底仍能通过审批。
- Verification: 定向与平台冒烟，按宿主逐项记录结果及限制。
- Rollback: 回退 v3 新增行为和相应夹具。
- Status: done

## Checkpoints

- 仅在用户批准当前 Plan 后实施。

## Verification / Review

- 2026-12-02 Step 7: GitHub Hooks 验证提交 257a330：Ubuntu、macOS、Windows 冒烟、评估、发布检查和 Todo 合并审计均通过。五宿主为配置与合成事件覆盖。[CI](https://github.com/hkwuks/TaskFlow/actions/runs/46825407330)

- 2026-12-02 Step 7 本地验证：Windows 完整冒烟退出 0，末项 WINDOWS OPEN STDIN PASSED in 151s。五宿主配置的首个匹配调用、同名重复忽略和研究兜底集成回归均通过。

- 2026-12-02 Step 3: 中英文 README、Skill 和运行时说明已对齐。五宿主事件入口和真实会话的覆盖限制记录在 reference/stage-host-wiring.md。

- 2026-12-02 Step 2: v2 已合入 PR #150。用本版能力上下文、账本竞态及工作树交接夹具复核继承的身份约束。

- 2026-12-02 Step 6: 真实批准拒绝裸声明、错锚点和在 Unaided 里遗留工具贡献。更正保留原始记录，拒绝共享占用及改动已批准版本。

- 2026-12-02 Step 5: 同一阶段的辅助检索未进入能力账本，预选调用在五个宿主合成输入中做了正向核对。

- `test-capability-context`、`test-host-parity`、`test-capability-contribution` 和 `test-ledger-lock` 定向通过。覆盖同阶段辅助检索、原误标声明、后台回执过期、错误产物锚点、Unaided 残留工具标记、并发占用和纠正后批准。
- 五宿主的合成事件均验证只记录预选能力。详见 `reference/stage-host-wiring.md`。
- 将 v3 的 `task` 与研究兜底的批准入口合并到临时夹具，`test-research-planning` 的 Unaided、显式工具贡献及引用证据的决策三条路径均得到 `approve OK`，缺失方法和证据仍拒绝。
- 复核五宿主的单次选择，未重新选择的同名调用未记作阶段贡献。Windows 生命周期及门禁定向通过，引用旧 Task version 的产物会被批准检查拒绝。旧审批、测试阶段与缺陷计划的烟测段通过。

- host-coverage/claude-code: verified | reference/stage-host-wiring.md
- host-coverage/codex: verified | reference/stage-host-wiring.md
- host-coverage/codebuddy: verified | reference/stage-host-wiring.md
- host-coverage/dsh: verified | reference/stage-host-wiring.md
- host-coverage/trae: verified | reference/stage-host-wiring.md

- 2026-11-21 Step 4: 回归先失败后通过；真实 WSL 输出错配提示，Windows Git Bash 正常列出候选并保留 idle unknown；普通不可访问路径和非 WSL 环境不误报。
- 2026-11-21 Step 1: 回归已复现；阶段、会话和调用快照协议已确定

- 协议：`capability-context stage` 显式绑定任务、版本、阶段、会话；调用开始时按 session ID 和 tool-use ID 保存快照，成功结束时写带身份证据；Test 使用 `release-test`。无法匹配时拒绝归属。
- 已通过：跨任务/阶段与乱序、会话隔离、失败调用、中断重试、Test 释放、账本锁、宿主合成对齐、交接/恢复，以及审批和 Test 阶段的独立 smoke 片段。
- 已通过：归属/异步快照/失败回调/幂等聚焦测试，非阻塞锁、工作区交接和宿主合成对齐测试，审批、Test 阶段、能力记录及宿主接线 smoke 片段；Shell 语法、hook JSON、技能结构与 `git diff --check`。
- 待完成：完整 smoke 和三平台 CI 尚未运行；该 CI 仅由面向 main 的 PR 或 main 推送触发。真实 Claude Code 会话及其他宿主字段未验证；v1 已本地提交为 64d2a71；v2 改动未提交，整体未发布、未安装。
- 限制：非阻塞锁竞争时可能漏记；子代理内部事件不自动归属，真实但不可观察的调用使用 declared。
- 回归：`hooks/test-capability-attribution` 在现有代码上输出 `FAIL unbound old invocation released a new task`，证实旧的无归属证据会释放新任务。同时复现 `FAIL PRD invocation released Plan`；临时夹具已删除。
- 设计约束：宿主事件的会话 ID 必须与阶段上下文绑定，避免同一工作区并发会话调用错归属；无会话身份时不推断。Claude Code 官方 hook 文档确认事件包含 session_id；其他宿主字段和可靠上下文建立方式尚需验证。异步调用还需要在启动时捕获阶段而不是仅在返回时读取当前阶段。

## Change Log

- v1：确认范围和归属设计。
- v2：按用户要求在同一工作区加入 WSL / Windows worktree 路径错配提示。
- 工作修订：核对 Claude Code 官方 hook 字段，修正 External Facts 为 yes；不改变已批准的身份绑定契约。
- v3：PR #150 中的 v2 实现和 WSL 诊断见 `old/v2`。用户确认按实际贡献和产物定位校验，并可审计更正草稿的登记。
- v3 PR #159 首轮 Ubuntu 冒烟报告技能文档遗漏了能力记录的固定说明。恢复原句并保留产物定位和纠正流程。
- v3 PR #159 第二轮 Ubuntu 冒烟定位到继承夹具仍传入旧参数。将夹具改为从标准输入读取有效发布记录，保留跨版本、同版本、跨阶段和跨任务断言。

## Pull request

- Summary：说明一次阶段选择只绑定一次匹配调用，审核具体贡献与当前工件，允许纠正待批准阶段并保留历史。
- TaskFlow traceability：当前 v3 任务、插件 hooks、双语文档、回归范围以及 `hkwuks/TaskFlow` 的 `main` 目标。
- Verification：将本地 Windows 冒烟、五宿主合成、研究两路径联测、差异检查以及 GitHub Hooks 结果逐项记录。
- Review boundaries：仅提交能力归属 v3 和本任务归档记录。注明真实宿主端到端验证及研究兜底独立分支。

## Follow-ups

- 在实际宿主会话中补齐阶段能力归属的端到端证据。

- 真实 Claude Code 宿主首写事件需要在目标机器验证。

## Version History

- v1 — 能力归属；已归档于 `old/v1/`。
- v2 — 在保留 v1 的基础上加入 worktree 诊断。
- v3 — 阶段能力选择、贡献定位与待批准阶段更正。
