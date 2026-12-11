# Plan — PR、Issue 模板与 CI 的仓库规则
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md#Interfaces, Data Flow, and Contracts`；`prd.md#Acceptance Criteria`。

## Reference Pointers

- `reference/hosting.md` 记录两平台文件位置、触发依据与远端配置边界。`TaskFlowDocs/repository-docs/index.md` 指向 `CONTRIBUTING.md` 和 `CODE_STYLE.md`。
- 当前实现见 `hooks/repo-rules`、`hooks/remote-todo` 与 `.github/workflows/hooks.yml`。

## Related Tasks

- 继承已归档 `TF-20261211-688510`（#168）提供的开工预检和贡献规范审批。此任务单独交付托管平台三类资产的识别、按用途核对和 AI 填充验收。
- 与 #169 的 Codex Action 交付分开。本任务修改共享规则路径，整合前核对最新主分支与两个入口的交互。

## Skills / Tools Used

- [PRD] Declared `request_user_input_async` — purpose: 用途和交付选择；outcome: succeeded；incorporated: 两平台范围、按用途核对和 CI 必须采用真实命令。
- [Spec] Declared `ci-cd-and-automation` — purpose: 确定真实 CI 的验证责任；outcome: succeeded；incorporated: 触发、runner、命令来源及成功和失败的验收。
- [Plan] Declared `planning-and-task-breakdown` — purpose: 分解跨平台发现、写入与验证；outcome: succeeded；incorporated: 先证实检测，再接交付核对，最后验证宿主。
- [Test] Declared `test-driven-development` — purpose: 规划能失败的最小回归；outcome: succeeded；incorporated: 同一真实检查命令分别模拟通过和失败，并先拒绝空模板正文。

## Capability Contributions

- [PRD] `request_user_input_async` | prd.md#Requirements | 用户选择 GitHub/GitLab、按用途核对、以仓库实际命令做 CI，并补充必须由 Agent 填实。
- [Spec] `ci-cd-and-automation` | spec.md#Interfaces, Data Flow, and Contracts | CI 写入只接受有命令、运行环境及触发依据的项目化配置，并要求检查实际失败能被报告。
- [Plan] `planning-and-task-breakdown` | plan.md#Step 1 — 发现真实托管文件并报告缺项 | 将路径解析作为阶段校验的依赖，最后核对跨宿主输出与真实用例。
- [Test] `test-driven-development` | plan.md#Step 2 — 填充模板正文并核对相关阶段 | 先用空正文和存在标题的占位内容触发失败，再用同名检查命令分别覆盖成功和错误返回。

## Preconditions

- v1 经用户批准后实施。创建分支前已核对远端 `main` 并快进到 `18521cc08c844182c538cc36fc611b65c68f2737`。
- 分支 `feature/2026-12-11-repository-collaboration-defaults` 已通过独立工作树关联本聊天。主工作树原有未提交修改未被带入。
- 适用仓库规范及现有 PR 模板已读取。CI 运行与真实外部提交以各自授权为准；开发验证先用本地夹具。

## Plan Review

- Verdict: sound
- Coverage: Step 1 验证平台、目录和报告（A1）。Step 2 验证适用阶段与正文（A2、A3）。Step 3 验证实际 CI、TaskFlow Issue 模板和五宿主（A4、A5）。
- Verifiability: 输入为具名 Git 仓库和正文夹具。检查找到的确切路径、开工无写入、空稿拒绝、命令真实失败和现有文件保留。
- Layer ownership: 公共命令提供跨宿主同一可检查边界；Agent 依据项目填写正文并核实语义；托管平台按原生规则读取模板及运行 CI。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-11 18:35 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 68980c003da3c175e65a8d0d1af1ba314f91d82f

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 核对发布清单及现有 Claude Code 启动或提示事件能引导到共享预检，运行阶段命令夹具。
- host-coverage/codex: Step 3 | 核对 Codex 的提示接线和 Windows 启动器执行跨目录的 GitHub/GitLab 发现与正文核对。
- host-coverage/codebuddy: Step 3 | 以 CodeBuddy 实际接线和对应事件输入核验共享预检，并运行阶段命令夹具。
- host-coverage/dsh: Step 3 | 以 dsh 桥接输入核对目标和提示，验证共享命令对同一夹具的结果。
- host-coverage/trae: Step 3 | 核对 Trae 发布接线和缺省工作目录事件输入，验证从已解析仓库得到相同结果。

## Steps

### Step 1 — 发现真实托管文件并报告缺项

- Goal: 从目标仓库找到或明确指出 PR/MR、Issue 与 CI 配置缺项。
- Dependencies: 用户批准 v1；GitHub 和 GitLab 平台文档。
- Files: `hooks/repo-rules` 与必要的共享解析；对应聚焦夹具。
- Implementation checklist:
  - [x] 先用 GitHub、GitLab、混合远端、显式路径和声明子项目夹具复现漏报。
  - [x] 实现无副作用的识别与路径输出，保留两个已有默认规则的检查。
- Acceptance: PRD A1。多个候选、空目录和仅 Issue chooser 配置都不会被误报。
- Verification: 检查 Git 状态、输出、路径与不可读或越界文件的处理。
- Rollback: 回退该步新增的只读发现入口和夹具。
- Status: done

### Step 2 — 填充模板正文并核对相关阶段

- Goal: AI 从仓库和任务证据填充项目模板及本次实际正文。阶段只核对用到的资产。
- Dependencies: Step 1。
- Files: 共享规则命令、`hooks/templates/`、`skills/taskflow/`、阶段夹具。
- Implementation checklist:
  - [x] 先验证标题、注释、占位正文及无关阶段不会被判为已完成。
  - [x] 加入 GitHub 与 GitLab 默认 PR/MR、Issue 模板说明。给出 Agent 从项目事实写入、选择已有模板和提交前核对的方法。
  - [x] 接入适用阶段的证据、替代和暂缓指引，并验收已有模板不被覆盖。
- Acceptance: PRD A2、A3。给一个真实 Bug/功能请求，能核对其正文有复现、目标、验证或可定位的缺口。
- Verification: 用实际入口运行无关阶段、相关阶段、空正文、项目化正文及现有模板夹具。
- Rollback: 回退阶段调用和默认模板，不改用户已有文件。
- Status: done

### Step 3 — 验证真实 CI 命令及五宿主，补本仓库 Issue 模板

- Goal: 将 CI 配置校验与仓库真实命令关联，用 TaskFlow 本仓库和两平台夹具验收。
- Dependencies: Step 1、Step 2。
- Files: CI 生成指导、`.github/ISSUE_TEMPLATE/`、现有 Bash 和 Windows smoke 入口及宿主记录。
- Implementation checklist:
  - [x] 写出可核验的 CI 命令来源、触发和运行环境；用成功、失败和没有适用命令的夹具验证。
  - [x] 新增 TaskFlow 问题报告与功能建议模板，记录本仓库现有 Hooks 工作流的验证方式。
  - [x] 逐项验证 Claude Code、Codex、CodeBuddy、dsh、Trae 并记录真实运行、夹具的证据与限制。
- Acceptance: PRD A4、A5。回归接入现有 CI，Issue 模板由真实项目内容指导填写；三平台上的验证计划可执行。
- Verification: 聚焦夹具、Todo 规则、宿主一致性、Skill 格式及 `git diff --check`；提交 PR 后记录已运行的 Hooks。
- Rollback: 回退本次模板、校验和测试入口。现有工作流定义继续保留。
- Status: done

## Checkpoints

- 已核对并关联工作树。预检确认已有贡献规范和代码风格文件。
- 编写计划前已核实本仓库 .github 内的现有文件及两个平台各自的仓库约定。

## Verification / Review

- GitHub [Hooks 运行 48802029670](https://github.com/hkwuks/TaskFlow/actions/runs/48802029670) 在 `0f1ba12a49fb3051f063532d7eabc16cdaae384d` 上全部通过，包括 Ubuntu、macOS、Windows 冒烟、Todo 合并审计、发布检查和 evals。

- 2026-12-11 Step 3: GitHub/GitLab CI 生成、真实命令失败和成功、Issue 表单、五宿主入口及清单均已复核。

- 2026-12-11 Step 2: 空稿拒绝、有效正文、替代与暂缓、已有模板保留及远端 Issue 模拟均通过。

- 2026-12-11 Step 1: 识别两平台和模糊远端的聚焦测试通过，预检无写入。

- GitHub/GitLab 路径、混合远端、开工只读和子项目共享 Git 根的夹具均通过。验证已有模板保留，替代或延期按用途生效。
- 模板中只有标题、注释、占位和空表头的稿件被拒。补入仓库事实和实际检查结果后的正文通过。GitHub、GitLab 的远端 Issue 模拟验证空稿不会登记或发送。
- 两个平台的 CI 生成夹具使用仓库跟踪的 Bash 检查。真实调用成功和失败均经验证，缺失或有语法错误的脚本拒绝安装。
- TaskFlow 新增带必填字段的 Bug 和功能 Issue 表单，依旧使用原有 PR 模板与 Hooks 工作流。Windows 启动器、Skill 验证、Hooks 清单和 Git 差异检查通过。
- 五个宿主入口验证见 `reference/host-coverage.md`。远端三平台已通过。GitHub Issue 表单由默认分支提供，原生 UI 可在合并后读取。

- host-coverage/claude-code: verified | reference/host-coverage.md
- host-coverage/codex: verified | reference/host-coverage.md
- host-coverage/codebuddy: verified | reference/host-coverage.md
- host-coverage/dsh: verified | reference/host-coverage.md
- host-coverage/trae: verified | reference/host-coverage.md


## Change Log

- v1 记录三项确认的产品政策，补入 AI 填充模板与实际正文的可验证要求。

## Follow-ups

- 用户已验收并同意合并。随 PR #170 归档。

## Version History

- v1 — planning.

## Pull Request

- Summary and scope: GitHub/GitLab 仓库协作资产的预检和按用途核对、AI 填充与空稿拒绝、使用真实脚本的可选 CI 配置，以及 TaskFlow 两份 Issue 表单。
- Task reference: TF-20261211-dfc18c，PRD、Spec 与 Plan 随同一草稿 PR。
- Base and target: hkwuks/TaskFlow 的 main 已核对为 18521cc08c844182c538cc36fc611b65c68f2737。
- Verification: 见 Verification / Review 与 reference/host-coverage.md。英文 PR #170 记录本地命令、实际结果和三平台 Hooks 运行。
- Review boundaries: 仅纳入当前任务文件。合并后可核对 GitHub Issue 选择器。
