# Plan — 为 TaskFlow 基础工作区写前防护设计可验证的发布例外，避免
> Task version: v2
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Version Inheritance

- Replaced scope: v1 逐次宿主确认及用户手动签发许可改为承接同一次明确发布请求；保留仓库范围、会话隔离、过期与撤销、混合目标及删除移动拒绝、七宿主覆盖、真实与合成证据区分、发布版本检查和最终提交批准。授权记录依赖 Agent 如实执行，不是同权限进程间安全边界；旧方案的 Codex 文档限制由 v2 解决。
- prd.md:5 | retained | prd.md#Goal
- prd.md:18 | retained | prd.md#Requirements
- prd.md:20 | retained | prd.md#Requirements
- prd.md:21 | retained | prd.md#Requirements
- prd.md:22 | retained | prd.md#Requirements
- prd.md:24 | retained | prd.md#Acceptance Criteria
- prd.md:26 | retained | prd.md#Acceptance Criteria
- prd.md:27 | retained | prd.md#Acceptance Criteria
- prd.md:28 | retained | prd.md#Acceptance Criteria
- prd.md:37 | retained | prd.md#In Scope
- prd.md:39 | revised | prd.md#In Scope | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- prd.md:40 | revised | prd.md#In Scope | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- prd.md:42 | retained | prd.md#Out of Scope
- prd.md:44 | retained | prd.md#Out of Scope
- prd.md:46 | retained | prd.md#Risks / Deferred Items
- prd.md:48 | revised | prd.md#Risks / Deferred Items | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- prd.md:49 | revised | prd.md#Risks / Deferred Items | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:4 | retained | spec.md#Objective and Success Criteria
- spec.md:8 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:10 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:11 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:12 | retained | spec.md#Architecture Boundaries and Responsibilities
- spec.md:14 | retained | spec.md#Project Structure / Affected Files
- spec.md:16 | retained | spec.md#Project Structure / Affected Files
- spec.md:17 | retained | spec.md#Project Structure / Affected Files
- spec.md:18 | revised | spec.md#Project Structure / Affected Files | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:19 | retained | spec.md#Project Structure / Affected Files
- spec.md:21 | retained | spec.md#Interfaces, Data Flow, and Contracts
- spec.md:23 | revised | spec.md#Interfaces, Data Flow, and Contracts | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:24 | revised | spec.md#Interfaces, Data Flow, and Contracts | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:25 | revised | spec.md#Interfaces, Data Flow, and Contracts | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:27 | retained | spec.md#Invariants and Compatibility
- spec.md:29 | retained | spec.md#Invariants and Compatibility
- spec.md:30 | retained | spec.md#Invariants and Compatibility
- spec.md:32 | retained | spec.md#Validation and Error Semantics
- spec.md:34 | retained | spec.md#Validation and Error Semantics
- spec.md:35 | retained | spec.md#Validation and Error Semantics
- spec.md:37 | retained | spec.md#Code and Test Constraints
- spec.md:39 | revised | spec.md#Code and Test Constraints | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:40 | retained | spec.md#Code and Test Constraints
- spec.md:41 | retained | spec.md#Code and Test Constraints
- spec.md:43 | retained | spec.md#Design Decisions and Alternatives
- spec.md:45 | revised | spec.md#Design Decisions and Alternatives | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:46 | revised | spec.md#Design Decisions and Alternatives | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- spec.md:47 | revised | spec.md#Design Decisions and Alternatives | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- plan.md:61 | revised | plan.md#Steps | v1 此项已核对，按一次发布授权调整，见该章节及 Step 2
- plan.md:67 | retained | plan.md#Steps
- plan.md:68 | retained | plan.md#Steps
- plan.md:69 | retained | plan.md#Steps
- plan.md:70 | retained | plan.md#Steps

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 根因和信任边界。
- [Spec] Declared `agent-skills:spec-driven-development` — 授权约束。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 分阶段验收。
- [Test] Declared `agent-skills:test-driven-development` — 授权和拒绝回归。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 区分发布授权和自报意图。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Invariants and Compatibility | 保留写前防护和授权边界。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 划分核验与回归。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 1 — Implement and verify | 覆盖未授权及混合写入。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 检查事件和拒绝回归。
- host-coverage/codex: Step 1 | 检查编辑与不支持 ask 的兜底。
- host-coverage/codebuddy: Step 1 | 检查事件适配。
- host-coverage/dsh: Step 1 | 检查桥接和适配。
- host-coverage/trae: Step 1 | 检查事件适配。
- host-coverage/gemini: Step 1 | 检查拒绝和兜底。
- host-coverage/copilot: Step 1 | 检查事件和无人值守限制。

## Preconditions

- 已阅读 `TaskFlowDocs/repository-docs/index.md`、`LICENSE`、`CONTRIBUTING.md`、`CODE_STYLE.md`；遵守七宿主覆盖和发布规程。
- 用户同意按仓库范围处理发布，不把 Agent 自报当作独立授权；无法验证时显式授权，发布提交须准确确认。

## Plan Review

- Verdict: sound
- Coverage: 发布范围、用户授权、拒绝、宿主差异和恢复。
- Verifiability: 合成事件回归与可用宿主实测分开记录。
- Layer ownership: 项目限定范围；宿主交互或用户许可提供授权；发布检查不变。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-22 22:58 +0800
- Approved version: v2
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 0659c979f1f8fc75487929903cff2b07b9a17afb

## Steps

v2：Agent 仅在可定位到用户明确发布请求时登记会话和仓库范围内的发布授权；复用现有发布文件声明、到期和撤销机制。宿主共享护栏允许授权范围内的可观察编辑，拒绝混合目标、移动、删除、过期或其他会话。记录依赖 Agent 如实承接用户请求，不是可抵御同权限伪造的安全边界。影响插件 `hooks/` 和 `skills/taskflow/`，适用全部安装用户。

### Step 2 — 一次授权及七宿主回归

- Goal: 将用户发布请求一次性用于发布准备，避免逐次重复确认。
- Dependencies: 用户已明确要求实现 v2；保留最终发布提交确认。
- Files: 发布写入护栏、许可、七宿主适配、发布说明及回归。
- Implementation checklist:
  - [x] 先覆盖登记前拒绝、跨范围、其他会话、取消、过期和混合写入。
  - [x] 实现受范围约束的会话授权并更新所有宿主流程。
  - [x] 运行专项测试及七宿主事件验证，记录真人交互限制。
- Acceptance: 用户明确要求发布后无重复授权即可准备声明范围内文件；未登记和越界均拒绝。用户请求由 Agent 判定，Hook 不能独立验证。
- Verification: 独立 Git 仓库事件夹具、原单次许可回归、七宿主适配和 CI。
- Rollback: 撤销 v2 实现及对应文档测试提交。
- Status: done

### Step 1 — Implement and verify

- Goal: 修复合法发布被基础工作区护栏误拦。
- Dependencies: 本会话用户对方案的同意。
- Files: 写入护栏、许可、宿主适配、文档与回归。
- Implementation checklist:
  - [x] 先覆盖授权、未经授权、混合目标、取消和并发的回归。
  - [x] 项目限定发布文件范围；仅可核验授权时放行，不支持时显式授权。
  - [x] 验证七宿主事件及发布流程，不扩大最终提交批准；真实宿主交互及 Codex 非文档限制见下。
- Acceptance: 发布准备受控完成；普通开发、删除、移动及未授权写入仍被拦截。
- Verification: 运行 hook 回归及仓库要求的测试，记录真机和夹具边界。
- Rollback: 撤销本任务实现及测试提交。
- Status: done

## Checkpoints

## Verification / Review

- v2 最终代码 [PR Hooks 51097720551](https://github.com/hkwuks/TaskFlow/actions/runs/51097720551) 的 Ubuntu、macOS、Windows Smoke、发布检查、评估及 Todo 检查均通过；七宿主事件为夹具验证，非七个真人宿主会话。
- 用户明确要求发布请求一次授权后继续实现、归档和合并，不重复请求同一授权；最终发布提交仍需遵循 `RELEASE.md` 的准确提交确认。

- 2026-12-22 Step 2: Release gate, legacy permit, host parity and Skill validation passed; user-request trust boundary recorded.

- v2 `hooks/test-release-write-gate`: passed on Windows Git Bash; Codex、Gemini 和其他宿主事件覆盖已登记发布、无登记、超出范围、过期、取消、混合目标及会话隔离。
- v2 `hooks/test-base-document-permit`: passed; 原有文档许可仍单次消费。
- v2 `hooks/test-host-parity`: passed with an isolated temporary Git fixture; all seven host coverage remains synthetic rather than live interaction.
- 多子项目回归先复现同一 Git 仓库中另一个项目错误继承发布状态；现将登记绑定具体项目路径，跨项目不得消费或撤销。
- v2 `quick_validate.py`: passed with existing torch Python and UTF-8 mode; `git diff --check` passed.
- Hook 无法独立验证用户原话；登记由 Agent 根据明确的用户发布请求执行，同权限进程可伪造记录。实际 v1.3.12 发布尚未执行。

- 2026-12-22 Step 1: Focused regressions and PR CI passed; host and Codex limitations recorded.

- `hooks/test-release-write-gate`: passed on Windows Git Bash; tests scoped confirmation, unsupported hosts, mixed targets, deletion, invalid configuration, expiration and per-session intent.
- `hooks/test-base-document-permit`: passed on Windows Git Bash after the change; existing document permit remains single-use and user-issued.
- Windows PowerShell synthetic `Write` event against the ninth configured path and a CRLF release-file list: `ask` in 4.88 seconds; this is a local timing, not a host latency guarantee. Initial run exposed CRLF rejection and was corrected before this measurement.
- Skill creator `quick_validate.py skills/taskflow`: passed using the existing torch Python environment with `PYTHONUTF8=1`. The default Python lacked PyYAML and its Windows default encoding could not read the skill.
- Seven-host results below are synthetic event checks and documentation review, not seven live host approval tests. The local Windows smoke suite was stopped after its relocation integration test used a temporary Codex worktree outside the project; no `relocate-test-*` directory remained on inspection. The local Bash smoke started before the final edits and failed the no-interpreter fixture on Windows because the copied Git Bash executable could not load shared libraries.
- PR workflow [51069236080](https://github.com/hkwuks/TaskFlow/actions/runs/51069236080) passed on Ubuntu, Windows and macOS; macOS passed on its third attempt after two cancellations without a runner. The docs-only follow-up workflow [51080466424](https://github.com/hkwuks/TaskFlow/actions/runs/51080466424) verified and reused those results.
- The real v1.3.12 base-checkout release has not been performed. Codex still requires the existing user-issued document permit; other hosts were checked with simulated events, not live user dialogs. Exact release-commit approval remains required.
- host-coverage/claude-code: verified | reference/hosts.md
- host-coverage/codex: verified | reference/hosts.md
- host-coverage/codebuddy: verified | reference/hosts.md
- host-coverage/dsh: verified | reference/hosts.md
- host-coverage/trae: verified | reference/hosts.md
- host-coverage/gemini: verified | reference/hosts.md
- host-coverage/copilot: verified | reference/hosts.md

## Change Log

- v2: 用户澄清发布请求本身授权必要准备，移除重复的用户签发许可；保留仓库最终发布提交确认及授权信任边界。

## Follow-ups

- Windows smoke's configured Codex hook launch checks ran with the real task checkout as cwd and left the synthetic `taskflow-smoke-writer` session in its ownership ledger. The test process was confirmed stopped and its own session released; isolate the launcher checks in a fixture checkout in a separate task. The real checkout was not eligible for reuse while it contained uncommitted task documents.

## Version History

- v1 — planning.
