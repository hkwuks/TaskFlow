# Plan — 会话环境快照
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

- `skills/taskflow/references/runtime.md`：五种宿主现有事件和已知限制。
- `CONTRIBUTING.md`：插件行为归属和五宿主验证要求。

## Related Tasks

- `TF-20261217-0292a1`：本任务。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — 将用户已确认的刷新策略转为可测试需求。
- [Spec] Declared `agent-skills:spec-driven-development` — 划分钩子、宿主与 agent 的职责。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 按失败优先、实现、宿主验收的依赖顺序拆解步骤。
- [Test] Declared `agent-skills:test-driven-development` — 先对可观察行为写失败测试，再实现并执行回归。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Acceptance Criteria | 将触发、隔离、失败和宿主接收分别转为验收条件。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Architecture Boundaries and Responsibilities | 区分采集快照、宿主传递和 agent 的授权判断。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 按测试、实现和多宿主验证排序，定义每步停止条件。
- [Test] `agent-skills:test-driven-development` | plan.md#Test Design | 使用外部可观察结果覆盖状态变化、故障和既有提醒。

## Preconditions

- 规格已由用户于 2026-12-17 确认；当前工作树及基线已由 TaskFlow 校验。
- 改动层为插件自身的 `hooks/` 和 `skills/taskflow/`，影响安装插件的用户，不更改模板规则或用户 AGENTS.md。
- 用户于 2026-12-17 授权推送分支并提交 Draft PR；不包含发布、合并或修改宿主全局设置。真实宿主不可用时保留证据缺口，不以模拟替代。

## Test Design

- 测试真实脚本的输入和输出：启动、同日重复、跨天、A→B→A 路径、不同会话、恢复和压缩；并发重复可有少量重复但不能抑制另一个会话。
- 注入独立日期/目录边界及只读、坏状态、无 ID、异常 JSON；验证原有提醒仍返回，输入不被阻断。
- 验证 Windows Git Bash 标识、Unicode/空格路径、JSON 编码、时区、缺失 Git 和非 Git 路径。
- 检查宿主输出信封和生命周期接线，并对真实可用宿主记录是否实际收到上下文；没有现场证据一律标为未实测。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 检查信封及真实宿主可用性，记录证据和限制。
- host-coverage/codex: Step 3 | 检查信封、可信钩子和实际会话可观察性。
- host-coverage/codebuddy: Step 3 | 检查适配、事件及未实测限制。
- host-coverage/dsh: Step 3 | 检查桥接信封、事件及未实测限制。
- host-coverage/trae: Step 3 | 检查接线、缺失 cwd/恢复压缩事件及退化。

## Plan Review

- Verdict: sound
- Coverage: Step 1 覆盖触发、隔离、编码与故障；Step 2 实现并保护旧提醒；Step 3 覆盖五宿主及可观察性，补全文档。
- Verifiability: 每步以真实脚本输出、可控状态和现有测试命令核对验收；宿主不可用不会被模拟测试冒充实测。
- Layer ownership: 更改插件钩子而非用户规则；测试以输入输出断言，不通过改写策略或忽略失败使检查变绿。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-17 13:41 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: f45bfb77631945a1241db3c58c1fb19a145399a7

## Steps

依次执行行为测试、实现和宿主验收；前一步的验收通过后再进入下一步。

### Step 1 — 行为测试与存储边界

- Goal: 先证明需求在当前实现上未满足，并锁定受约束的状态策略。
- Dependencies: 已确认规格。
- Files: `hooks/test-environment-context`（新建），必要时相关现有测试入口。
- Implementation checklist:
  - [x] 写入 Test Design 中可确定的行为测试，记录当前失败及原因。
  - [x] 测试数据只放工作树内项目临时目录；记录可运行的 Git Bash 命令。
- Acceptance: 至少启动和同日／跨日行为的测试因缺失功能失败，而非环境错误；状态位置和安全退化有可复现断言。
- Verification: `bash hooks/test-environment-context`，核对非零结果和具体断言。
- Rollback: 移除本步骤新增测试，不动原有测试及用户数据。
- Status: done

### Step 2 — 实现快照与条件刷新

- Goal: 注入短快照，安全处理会话状态和旧提醒。
- Dependencies: Step 1 的红灯和已批准规格。
- Files: `hooks/session-start`、`hooks/prompt-reminder`、必要的 `hooks/environment-context` 及相关宿主配置。
- Implementation checklist:
  - [x] 先使用宿主提供的插件私有数据目录按宿主和会话隔离状态；仅在目录可用且可靠时做去重。没有此目录时，使用项目内 Git 工作树私有元数据；无可靠身份或存储则启动尽力输出、后续按安全退化并明确说明。
  - [x] 私有状态只包含必要的日期与路径信息，限制权限，原子替换，避免等待锁；不扫描或删除其他用户文件。项目本地退化无法保证跨项目 A→B→A 去重，必须标明而非声称支持。
  - [x] 按用户批准事件注入带时区的采集时间、原生系统类型、会话工作目录和可识别项目根；已有提醒继续正常输出。
  - [x] 添加精确时间需重新查询的提示，不将快照作为权限授予。
- Acceptance: Step 1 适用场景转绿；同日无重复正文，变化时刷新；状态失败不影响原提醒或用户输入。
- Verification: `bash hooks/test-environment-context`，以及以项目内空夹具路径为参数运行 `bash hooks/test-host-parity <fixture>`。
- Rollback: 回退此步骤钩子变更，保留用户项目及其他会话状态。
- Status: done

### Step 3 — 宿主验证、文档和审查

- Goal: 验证兼容边界和完整性，不夸大运行时证据。
- Dependencies: Step 2 通过聚焦测试。
- Files: `skills/taskflow/references/runtime.md`、`hooks/README.md`、`README.md`、`README.zh-CN.md`、测试入口和任务记录。
- Implementation checklist:
  - [x] 对五宿主完成合成事件及输出验证；真实宿主接收未现场验证，详见证据记录。
  - [x] 运行 `bash hooks/smoke-test` 和 Windows 可用的 `hooks/smoke-test-windows.ps1`；记录未运行及原因。
  - [x] 同步用户文档：快照时效、存储和隐私、信任要求、非 Git 和不支持事件的退化。
  - [x] 审查变更与全部 PRD 条件；记录每个宿主的独立证据、剩余风险和回滚方式。
- Acceptance: 现有检查通过或明确报告不可用；五宿主证据按真实、模拟、文档分级，文档与实现一致。
- Verification: 聚焦测试、host-parity、smoke 及可用宿主现场检查；按 Repository Rule Checks 填证据。
- Rollback: 分别回退代码与文档变更，不删除任何其他任务或用户资料。
- Status: done

## Checkpoints

- Step 1 完成后核对红灯；Step 2 完成后核对聚焦测试；Step 3 完成后执行验收审查。

## Verification / Review

- 2026-12-17 Step 3: Five-host synthetic checks and three-platform CI passed; live host delivery not verified.

- 2026-12-17: Hooks CI passed for code commit ad4ccc84a1792ef56aeb5a88f8c3ed332cd66d1c on Ubuntu, macOS and Windows: https://github.com/hkwuks/TaskFlow/actions/runs/50016901998.
- Skill format validation passed using the existing Python environment; git diff --check passed.
- Five-host coverage below refers to synthetic hook event and envelope checks, not live host delivery.
- host-coverage/claude-code: verified | reference/host-coverage.md
- host-coverage/codex: verified | reference/host-coverage.md
- host-coverage/codebuddy: verified | reference/host-coverage.md
- host-coverage/dsh: verified | reference/host-coverage.md
- host-coverage/trae: verified | reference/host-coverage.md

- 2026-12-17 Step 2: focused lifecycle and host-parity passed

- 2026-12-17 Step 1: RED hook missing; focused lifecycle, host isolation, concurrency and Git fallback now pass

- 2026-12-17：`bash hooks/test-environment-context` 通过；涵盖日界、路径变化、宿主／会话隔离、并发会话、无 ID、无效输入、不可用状态、目录冲突、Git 回退与五宿主信封。
- 2026-12-17：经 Windows `run-hook.cmd` 重跑专项测试通过，新增 `resume`、`compact` 事件及宿主对应 matcher 断言；Trae 按已记录限制不要求这两个来源。
- 2026-12-17：针对 CodeBuddy 和 Trae 的钩子数量检查，分别确认原有 7 条加新环境钩子 2 条；两项定向检查、shell 语法和 `git diff --check` 通过。
- 2026-12-17：补充两份钩子目录清单中的新脚本与测试，直接运行 smoke 中的目录清单比较段，通过。
- 2026-12-17：`bash hooks/test-host-parity <project-local-fixture>` 通过；Bash 语法和五份 JSON 解析通过，`git diff --check` 通过。
- 2026-12-17：Codex 配置的 Windows 命令实跑合成事件，启动输出快照、同日下一输入无输出。真实宿主消费尚未确认，见 `reference/host-coverage.md`。
- 2026-12-17：直接经 Windows `run-hook.cmd test-environment-context` 运行最新测试通过；`TASKFLOW_STDIN_SELFCHECK=1` 下的 Windows 基础生命周期与测试入口通过。该模式不是全量 Windows 回归。
- 2026-12-17：首次 Windows 专项测试因执行策略失败；单次进程级 bypass 后，沙箱拒绝 Git 元数据写入；提升权限后发现临时路径继承父仓库，设置 Git ceiling 后继续运行。系统执行策略没有更改。
- 2026-12-17：首次完整 smoke 因项目内临时路径继承父 Git 仓库失败；Windows 全量回归因后续迁移测试默认使用项目外目录而主动中断，迁移测试未运行。项目内隔离模式的 Windows 基础生命周期和新增测试入口通过。
- 2026-12-17：修正夹具边界后完整 smoke 通过先前失败的多任务测试，但在既有 `test-remote-todo-concurrency` 报 `FAIL concurrent create accepted`。单独重现：模拟请求记录文件创建于 15:13:21、最后写入于 15:13:24，第一次输出于 15:13:23 完成；2 秒模拟调用窗口在第二次到达前已结束。相关测试和 `remote-todo` 相对 HEAD 无 diff；HEAD 副本原测试单独通过，在临时副本将等待延长至 15 秒后也通过。证据支持 Windows 进程启动导致时序不稳定，完整回归未通过，不将延长等待的试验等同原回归通过。
- 未测量真实模型是否遵循快照或节省的 token 数。
- 2026-12-17：原并发测试在当前工作树再次单独失败。测试层已改为信号同步，让第一个模拟请求保持占用直至第二个调用返回或到达服务端；原业务逻辑未改。修复后原测试通过；临时无保护模拟程序的反向对照如预期报 `FAIL concurrent create accepted`。完整 smoke 重跑时并发测试通过，但随后 `test-remote-todo-migrate-dedup` 以 `FAIL existing marker not reported` 失败；同一测试单独运行四次均通过，根因未确认。完整 smoke 仍为失败，不宣称通过。
- 2026-12-17：按用户要求单独调查迁移去重测试，使用与 smoke 相同的 `CODEX_THREAD_ID`、Git 搜索边界和项目内临时目录连续运行六次，六次通过；成功样本的 GitHub/GitLab 输出均明确报告已存在迁移标记。上次 smoke 失败时的内部 `gh.out` / `gl.out` 随自动清理丢失，无法确认实际退出原因。涉及的业务和去重测试文件相对基线无改动；这些证据不构成失败根因证明或整套测试通过。
- 本地 Windows 小样本：首次约 1177 ms、两次同日无输出约 810/892 ms；未剔除 PowerShell 管道和 Git Bash 启动开销。

## Change Log

- 2026-12-17 v1 — 用户确认规格；依据宿主现有事件及受限状态存储形成实施计划。
- 2026-12-17 v1 — 生命周期测试先因钩子不存在失败；实现独立钩子及五宿主接线，补充输入和存储故障测试。
- 2026-12-17 v1 — 补充项目内 TaskFlow 技能对私有快照缓存的边界；CodeBuddy 当前官方文档与旧版包观察区分记录。
- 2026-12-17 v1 — 完整回归暴露既有并发测试的固定 2 秒窗口失效；修正测试层为显式同步，并以无保护反向对照验证断言。
- 2026-12-17 v1 — 按用户要求停止反复执行整仓库回归，聚焦新钩子行为和接线；补充恢复与压缩事件断言，保留此前全量回归失败的记录。
- 2026-12-17 v1 — 用户要求先保留未确认的全量回归失败并提交 Draft PR；在 PR 中披露失败与真实宿主验证缺口，不将任务标记为已验收或归档。
- 2026-12-17 v1 — 同步 CodeBuddy 和 Trae 的钩子数量断言，使其包含新增的两个生命周期钩子；已定向验证。
- 2026-12-17 v1 — 将环境钩子及其测试补入两份钩子清单，按现有 smoke 的清单比较逻辑验证。

## Follow-ups

- Trae 的恢复/压缩事件存在已记录限制；CodeBuddy 当前官方文档与先前版本观测不同，待真实宿主验证。

## Version History

- v1 — 规划。
