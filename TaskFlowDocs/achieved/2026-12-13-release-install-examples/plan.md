# Plan — 自动更新并校验双语固定版本安装示例

> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md#Interfaces, Data Flow, and Contracts`。

## Reference Pointers

- `prd.md#Background / Confirmed Facts` 记录最小复现。

## Related Tasks

- TF-20261213-160884。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: `v1.3.6` 的版本号、标签与 catalog 正确，但两份 README 的示例仍是 `v1.3.5`。隔离地把 `v1.3.7` 双语 Codex 命令改回旧版本时，`release-check --prepare` 仍返回 0，因为原读取器只读 `# ... Version:`。`v1.3.7` 当前的安装命令已手动更正。
- [Spec] Declared `agent-skills:api-and-interface-design` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: 发布脚本负责抽取并更新已存在的固定版本字段；安装端仍以单一版本标签选择仓库，测试用临时 Git 项目。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: 按先复现、再修实现、最后验证调用方的依赖拆为三步。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: 真实双语示例的所有安装引用随测试版同步。将任一语言的 Codex ref、clone 目标或宿主本地路径改旧，或删掉应有的固定版本命令，检查失败。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | `v1.3.6` 的版本号、标签与 catalog 正确，但两份 README 的示例仍是 `v1.3.5`。隔离地把 `v1.3.7` 双语 Codex 命令改回旧版本时，`release-check --prepare` 仍返回 0，因为原读取器只读 `# ... Version:`。`v1.3.7` 当前的安装命令已手动更正。
- [Spec] `agent-skills:api-and-interface-design` | spec.md#Interfaces, Data Flow, and Contracts | 发布脚本负责抽取并更新已存在的固定版本字段；安装端仍以单一版本标签选择仓库，测试用临时 Git 项目。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 复现发布检查漏报 | 按先复现、再修实现、最后验证调用方的依赖拆为三步。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — 验证双语示例在五宿主的安装路径 | 真实双语示例的所有安装引用随测试版同步。将任一语言的 Codex ref、clone 目标或宿主本地路径改旧，或删掉应有的固定版本命令，检查失败。

## Preconditions

- 当前分支基于已核实的远端 `main@a2b0afe`，在独立工作树执行。
- 已阅读 `CONTRIBUTING.md` 和 `CODE_STYLE.md`。承接用户确认的本地验收范围，等待 v1 计划批准后开始修改脚本。
- 范围为仓库自己的维护流程及已有发布工具。

## Plan Review

- Verdict: sound
- Coverage: 真实双语示例的所有安装引用随测试版同步。将任一语言的 Codex ref、clone 目标或宿主本地路径改旧，或删掉应有的固定版本命令，检查失败。
- Verifiability: 用原命令在隔离环境重现失败，修改后分别断言正反例及既有行为。
- Layer ownership: 发布脚本负责抽取并更新已存在的固定版本字段；安装端仍以单一版本标签选择仓库，测试用临时 Git 项目。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-13 00:20 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 15ac547ae70545c3a5b029267d006ddb3f38716e

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 验证双语 Git URL 标签和 Claude 插件清单版本。
- host-coverage/codex: Step 3 | 验证双语 marketplace 的 --ref 更新和 Codex 清单版本。
- host-coverage/codebuddy: Step 3 | 验证 clone 目录、双语本地 marketplace 路径和目录引用。
- host-coverage/dsh: Step 3 | 验证双语本地包路径和 package.json。
- host-coverage/trae: Step 3 | 验证双语共享检出标签和目录，以及 Trae 从对应检出取文件的路径。

## Steps

### Step 1 — 复现发布检查漏报

- Goal: 复现发布检查漏报。
- Dependencies: 经批准的 v1。
- Files: `hooks/smoke-test` 或现有发布测试入口。
- Implementation checklist:
  - [x] 用临时仓库提取两个真实 README，给旧版本安装命令仍通过的场景写回归。
- Acceptance: 目标和预期结果具备可复核证据。
- Verification: 运行发布脚本现有测试段，并记录修前放过旧版本的退出码。
- Rollback: 回退本步骤新增的行为和测试。
- Status: done

### Step 2 — 共享安装命令读取与写入规则

- Goal: 共享安装命令读取与写入规则。
- Dependencies: 完成 Step 1。
- Files: `hooks/release-version`、`hooks/release-check` 与共享 release 解析逻辑。
- Implementation checklist:
  - [x] 在现有暂存写入里更新命令的版本位置并读回。只读取和改写目标命令，原发布元数据的校验不变。
- Acceptance: 目标和预期结果具备可复核证据。
- Verification: 在临时仓库用 `hooks/release-version` 准备新版本，再跑 `hooks/release-check --prepare`。
- Rollback: 回退本步骤新增的行为和测试。
- Status: done

### Step 3 — 验证双语示例在五宿主的安装路径

- Goal: 验证双语示例在五宿主的安装路径。
- Dependencies: 完成 Step 2。
- Files: 上述脚本、`README.md`、`README.zh-CN.md` 和两个市场目录。
- Implementation checklist:
  - [x] 按当前文档检查 Claude Code、Codex、CodeBuddy、dsh、Trae 的版本选择入口，核实中英文一致以及缺失和错误都退出非零。
- Acceptance: 真实双语示例的所有安装引用随测试版同步。将任一语言的 Codex ref、clone 目标或宿主本地路径改旧，或删掉应有的固定版本命令，检查失败。
- Verification: 走过成功更新、两种语言各自过期、某条命令缺失、非固定命令未修改，记录声明覆盖的五个宿主。
- Rollback: 回退本步骤新增的行为和测试。
- Status: done

## Checkpoints

- v1 发布基线保持现有记录，完成后提交整个任务的可验证改动。

## Verification / Review

- 2026-12-13 Step 3: 用真实双语文档验证五宿主路径，并核对缺命令和过期版本的拒绝。

- 2026-12-13 Step 2: 共享发布命令解析，当前标签和合成版本均验证通过。

- 2026-12-13 Step 1: 记录修前旧 ref 错误通过和两份 README 校验反例。

- 修复前，仓库发布回归报告 FAIL stale Codex installation ref accepted。修复后，Windows Git Bash 上 release-check、schema、release-version 及历史标签夹具段全部通过。
- 以 v1.3.7 的双语真实 README 在独立临时 Git 仓库准备合成版本 1.3.8。安装及 plugin list 版本字段随版本同步，其他行原样保留。缺命令时在替换文件前停止，两种语言的旧 Codex ref 分别被拒绝。
- 工作流路径判断现在将发布检查器及共享规则纳入 release job。路径分类和两处 hooks 清单回归均通过。
- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

## Pull Request

- Summary 与 Scope 对应双语固定版本安装命令。TaskFlow traceability 记录 TF-20261213-160884、本任务文件、目标 hkwuks/TaskFlow 和 main 基线 a2b0afe。
- Verification 对应本计划的本地结果、`git diff --check`、Skill 校验及即将运行的 GitHub Hooks。
- Review boundaries 对应本任务数据、验证边界及已核对的文件范围。用户确认将四个独立工作树的已验证修复一起提 PR，在通过 CI 后归档并合并。
- [PR #173 的 Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/49001772407) 在合并四项修复的代码提交 72f2305 上通过，包括 Ubuntu、macOS、Windows 冒烟、发布校验、场景评估及 Todo 合并审计。

## Change Log

- v1 编制复现、实现和回归顺序。

## Follow-ups

- 运行现有回归入口和本机隔离 fixture，保留五宿主安装文档级证据。

## Version History

- v1 — planning.
