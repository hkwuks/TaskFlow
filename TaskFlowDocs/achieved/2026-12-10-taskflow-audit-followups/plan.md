# Plan — 修复近期 TaskFlow 工作流
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Related Tasks

- `TF-20261112-f593c5` 既有子目录与版本回退点事项，核对本次覆盖，保留其子模块议题。
- `TF-20261110-0c7346` 既有真实宿主验证，原工作树有未提交规划；复用其已核实的证据，不改动该草稿。
- `TaskFlowDocs/2026-12-01-recurring-tasks/` 已有长研究任务设计，本次增加真实研究记录的隔离验收。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 分开复现启动误判与续接失败，分别记录触发条件及预期行为。
- [Spec] Declared `agent-skills:spec-driven-development` — 定义 Git 检出、项目目录、归属凭证与写入的接口和失败语义。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 从项目发现切到完整任务，再连接写入和研究验证。
- [Test] Declared `agent-skills:test-driven-development` — 先复现目录误判、错误的锁提示和交付缺证，再跑成功与旧路径回归。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Acceptance Criteria | 从已有根 Todo 的最小复现提取不新建子目录的断言，并由双 Todo 场景提取归属冲突的反例。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Architecture Boundaries and Responsibilities | 分开仓库级 Git 身份与项目级任务、索引、证据。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 把实际写入前的项目选择放在共同前提上，同时保留独立可验收的占用和研究切片。
- [Test] `agent-skills:test-driven-development` | plan.md#Test Design | 先用双子项目和两会话构造失败，再检查同名项目任务和分批研究的最终状态。

## Preconditions

- [x] 本地与远端 `main` 在创建分支前核实一致，提交为 `9c93c55d7b62b2be9686a81898e6941132d17ef5`。
- [x] 已按 TaskFlow 的受管理流程复用项目内归档工作树。当前路径为 `.worktrees/2026-12-10-taskflow-audit-followups`，分支为 `fix/2026-12-10-taskflow-audit-followups`。
- [x] 已阅读仓库的 `TaskFlowDocs/repository-docs/index.md`、`CONTRIBUTING.md`、`CODE_STYLE.md` 与运行时说明。按适用文档的五宿主规则验收。
- [x] 用户已选定用户指定子项目、遗留目录保留并单独决定迁移、使用实际记录隔离回放与 Codex 唤醒核对。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 7 | 检查 `hooks/hooks.json`，运行真实可用入口与事件夹具。
- host-coverage/codex: Step 7 | 检查 `hooks/hooks-codex.json` 和启动适配，用真实可用的 Codex 会话及唤醒核对，记录嵌套写入的覆盖等级。
- host-coverage/codebuddy: Step 7 | 检查 `hooks/hooks-codebuddy.json` 和共享入口，运行宿主事件夹具并标明实际可用性。
- host-coverage/dsh: Step 7 | 检查 `dsh/index.js` 和 `hooks/hooks-dsh.json` 到共享入口的路径，运行 dsh 事件夹具。
- host-coverage/trae: Step 7 | 检查 `hooks/hooks-trae.json` 和安装入口，运行 Trae 事件夹具并标明实际可用性。

## Plan Review

- Verdict: sound
- Coverage: 首个子项目路径在 Steps 1–2 闭环，Step 3 覆盖释放诊断，Step 4 覆盖首次写和宿主缺口，Steps 5–6 覆盖研究交付和周期执行，Step 7 对照五宿主声明。路线图可选性在 Step 1 验收。
- Verifiability: 从两个项目同名 Todo 的成功与拒绝路径均可追到实际工件和 Git 记录。占用失败能核对保存前后的状态。研究证据缺项可追到样例、缺口和下一轮结果。
- Layer ownership: Git 决定检出与基线，用户声明任务作用域，插件校验可观察入口及证据记录，Agent 审查研究工件内容，宿主记录实际唤醒结果。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-10 11:29 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 8c7c5288eedd6571d2f25fcda2c7c3ab8a3284be

## Steps

先让用户指定的项目能从启动一直走到归档，再接入占用诊断和写入守卫。通过这一共同入口后，分别验证研究交付和周期接续。

### Step 1 — 项目发现、配置和路线图路由

- Goal: 项目发现、配置和路线图路由。
- Dependencies: 无。
- Files: hooks/session-start、hooks/prompt-reminder、hooks/repository-docs-context、共享项目解析。
- Implementation checklist:
  - [x] 编写根项目、已指定子项目、独立 Git 项目、遗留冲突和可选路线图的失败用例。把共享项目解析接入正常启动与上下文；配置读取范围限制在当前 Git 仓库。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 同一个普通子目录不会派生项目；两个指定项目有各自工作目录和索引；旧目录保持原位。
- Verification: 执行真实 Git 目录夹具并检查启动上下文和生成文件；检查无/有 ROADMAP 两种路径。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

### Step 2 — 让任务正常入口在指定子项目内闭环

- Goal: 让任务正常入口在指定子项目内闭环。
- Dependencies: Step 1。
- Files: hooks/task-workspace、hooks/task、hooks/worktree-entry、hooks/version-baseline、hooks/archive、hooks/reuse-worktree。
- Implementation checklist:
  - [x] 测试项目冲突、根下同名任务、明确续接、审批与归档，再接入项目归属及交接校验。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 从指定子项目完成登记、规划、继续、归档和跨项目复用。全程同一项目归属，另一项目的文件和证据不变。
- Verification: 读取实际 Git 元数据、任务文件、版本回退点和两个项目的归档；重跑既有无声明仓库夹具。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

### Step 3 — 区分释放失败和恢复路径

- Goal: 区分释放失败和恢复路径。
- Dependencies: Step 2 的项目与 Git 身份边界。
- Files: hooks/ledger-lock、hooks/worktree-owner 与主动写入命令。
- Implementation checklist:
  - [x] 在已有非阻塞锁上区分权限、坏路径、竞争与等待交接，使调用者输出对应处理动作。测试两会话持有和逐个释放。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 失败后没有虚假的释放；真实锁竞争、写入权限和过期记录有不同结果。最后一个有效持有者释放后，具备可信证据的工作树可复用。
- Verification: 运行 ledger-lock、worktree-ownership、worktree-candidates、reuse-worktree。查占用、锁和 Git 状态。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

### Step 4 — 补首次登记与写入预检并核对宿主入口

- Goal: 补首次登记与写入预检并核对宿主入口。
- Dependencies: Steps 1–3。
- Files: hooks/base-write-gate、hooks/worktree-entry、hooks/prompt-reminder、宿主声明。
- Implementation checklist:
  - [x] 把提示接到正确项目。检验支持事件可阻断和不可观察入口提示显式预检。使用空白隔离仓库测试从只读转换到写入。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 按实际事件区分自动拦截和显式预检。只读、发布和原有非开发文档例外可用。
- Verification: 核对受支持事件和实际可运行的宿主，分别记录工具和入口。不可获取的真实事件明确记为待证。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

### Step 5 — 研究交付验收和兜底

- Goal: 研究交付验收和兜底。
- Dependencies: 可与 Step 3 独立。
- Files: hooks/task、hooks/research-planning、hooks/research-evidence、通用 Skill 文档。
- Implementation checklist:
  - [x] 用 GoGo 类现场问题核对真实样例和最终文件。补齐计划到最终交付的覆盖与异常记录，测试使用合适阶段能力和 Unaided。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 少量真实样例中可追踪每个关键字段、来源和缺失处理。删掉关键记录后，进度或完成校验准确报告缺口。
- Verification: 运行已有研究夹具和新增失败用例，打开实际最终产物，对照计划与原始摘要。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

### Step 6 — 回放真实研究记录并核对 Codex 唤醒

- Goal: 回放真实研究记录并核对 Codex 唤醒。
- Dependencies: Steps 2、3、5。
- Files: hooks/task-run、hooks/task-dispatch、任务验证记录。
- Implementation checklist:
  - [x] 在项目内隔离回放真实研究记录。制造旧缺口、新数据、争抢或上轮中断。比对真实唤醒结果与工作树、父任务、关闭状态。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 至少两轮，旧窗口接续、新窗口推进、重复调用和父任务汇总都有读回证据。不改变业务项目的日程。
- Verification: 记录窗口级摘要、证据引用、实际忙状态和唤醒回执。只保存脱敏材料与可共享证据。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

### Step 7 — 覆盖五个支持宿主并验收整体工作流

- Goal: 覆盖五个支持宿主并验收整体工作流。
- Dependencies: Steps 1–6。
- Files: 宿主 manifest 与 hooks 配置、通用 Skill、测试入口。
- Implementation checklist:
  - [x] 核对 Claude Code、Codex、CodeBuddy、dsh、Trae 的实际走线。跑完整测试和仓库规范检查。
  - [x] 读回本步涉及的状态、工件和失败提示。
- Acceptance: 五个入口逐项有证据。真实宿主、回放和事件夹具分别标注。项目级回归覆盖一条任务从开始到归档和一条研究从计划到接续。
- Verification: 运行定向套件、Windows 冒烟、可用平台的 CI 或实机核对，并读回任务归属和占用。
- Rollback: 单独回退本步提交，保留原有任务及会话记录。
- Status: done

## Test Design

- 集成夹具中布置仓库根两个普通目录、两个用户指定子项目和一个独立 Git 子仓库。用相同 Todo ID 和任务名制造歧义，确认显式选择、拒绝结果和实际文件位置。
- 工作树夹具分别制造不可写记录、真实暂时锁、残留交接和两个有效持有者。逐次检查状态、可重试行为和原其他会话成员。
- 研究夹具用一条字段实际缺失的记录及跨轮旧缺口，分别检查无法验收与续跑后明细读回。既有合成事件仅作为脚本回归证据。

## Checkpoints

- 形成项目与生命周期首个完整回归后做代码检查点。继续用独立检查点记录占用、宿主和研究相关改动。
- 停下来等批准或验收时，完成最后一次写入后释放本会话。恢复时按 Todo 和 v1 重新领取。

## Verification / Review

- 已核实真实 Benchmark 场景同时存在两个 Todo 路径，并用已安装版本复现普通子目录启动误建索引。
- 已核实 SparkInfer 有一笔真实未释放记录，静态定位到锁库混淆底层写入失败的路径。具体那次命令的系统失败原因仍待隔离复测。
- 已核实仓库检查接受没有 `ROADMAP.md` 的检出，而路由仍给出缺失提示。
- 现有研究证据包含真实 Codex 唤醒的合成夹具结果。实施阶段核验新上下文和脱敏真实材料。

- 项目归属回归先在旧版复现了普通子目录生成索引和已有子项目 Todo 查找失败。候选版已通过按项目启动、明确续接、同名 Todo、仓库级回退点、归档及 Alpha → Beta 受管理复用的定向验证。
- 锁回归分别区分占位创建、已有锁和账本路径不可写。旧归档交接回归仍覆盖同时持有、放弃的会话、已删除本地分支恢复及 detached 归档。
- 研究批准及完成定向回归通过。验证了同一标准的工具和 Unaided 路径，拦住缺交付、缺审查、必验仍未知及批准后修改验收条件。可保留的未知项有实际报告、影响和后续查证。
- Windows 全量冒烟、Skill 校验以及差异检查通过。定向模拟交接日志写入失败后，恢复了原项目、分支、释放记录及快照，随后完成正常复用。
- PR 首轮冒烟发现两处跨平台问题。Ubuntu 和 macOS 的归档回滚夹具复制了部分钩子，新依赖未随夹具部署。Windows runner 在 261 字符的快照路径上无法直接打开散列输入。回滚夹具现使用完整钩子目录，仅替换归档命令。交接仍用 Git 计算同一散列，文件通过标准输入读入。
- 第二轮 Ubuntu 和 macOS 已通过归档回滚，随后发现旧的盘符路径夹具把假 Git 根与真实目录前缀混用。夹具现在由真实仓库提供工作目录、分支和提交，仅模拟带盘符的 Git 元数据路径。
- 第三轮 Ubuntu 已通过盘符夹具和后续宿主验证。按目录清单的完整性检查，在 `hooks/README.md` 和技能运行参考中补齐两个新增运行脚本和两个测试脚本。
- 五宿主声明入口已逐项读回。已执行 Windows 可观察写入夹具。宿主看不到的写入保留明确的工作区预检与限制说明。
- 真实 Codex 单次唤醒成功补齐旧窗口、处理新窗口并由父任务读回。只使用 7 条公开的 CI 记录样本。验收日程已暂停，夹具已清理。[实际唤醒](codex://threads/01a25e1d-efca-70a2-ac71-55d1b7a75dd8)
- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

## Change Log

- 2026-12-10 — 初始方案。在需求澄清后以用户显式指定项目替代强制并入仓库根的方案。

- 2026-12-10 — 项目归属、工作树诊断、写入护栏及研究续跑已实现。研究验收使用批准指纹约束交付路径、验收标准和未知项规则。

## Follow-ups

- 任何真实宿主尚无法观察的事件应写入验收及已有验证事项。旧目录迁移由所属项目单独决定。

## Pull request

- User acceptance: 2026-12-10，用户在三平台 CI 通过后指示合并 PR #166。

- PR: [#166](https://github.com/hkwuks/TaskFlow/pull/166)，草稿。

- TaskFlow traceability: TF-20261210-02014b v1，任务文档归档至 `TaskFlowDocs/achieved/2026-12-10-taskflow-audit-followups/`。范围对应项目目录识别、写入预检、工作树交接、研究验收及定时续跑。
- Base and target: `hkwuks/TaskFlow` 的 `main`。推送前核对远端基线为 `9c93c55d7b62b2be9686a81898e6941132d17ef5`，修复从任务分支提交英文草稿 PR。
- Verification: `git diff --check origin/main...HEAD`、TaskFlow Skill 校验、Windows 全量冒烟和交接故障注入回归均已通过。五宿主核对和实际 Codex 唤醒见 `reference/host-validation.md`。GitHub Hooks 已通过，所测提交为 0f32dab，包含 Ubuntu、macOS 和 Windows 冒烟。 [Hooks 运行记录](https://github.com/hkwuks/TaskFlow/actions/runs/48480202464)
- Review boundaries: 改动限于插件、验证夹具、用户文档和当前任务记录。宿主未投递的写入需要显式工作树预检。Codex 实际定时唤醒与其余四个宿主的入口及事件夹具分别记录。

## Version History

- v1 — planning.
