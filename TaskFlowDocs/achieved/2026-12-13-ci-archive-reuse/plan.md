# Plan — 归档待办条目时复用已通过的 CI

> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md#Interfaces, Data Flow, and Contracts`。

## Reference Pointers

- `prd.md#Background / Confirmed Facts` 记录最小复现。

## Related Tasks

- TF-20261110-8c4e24。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: 本地回放了 #171 的 `2ea88b5..b690d26` 和 #172 的 `f5f6659..2b93134`。两者均只因 `TaskFlowDocs/todo.md` 被 `docs_only` 拒绝，移除该路径后通过。Todo 中的 `## Item template` 被 Smoke 读取，所以不能豁免整个文件。
- [Spec] Declared `agent-skills:api-and-interface-design` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: GitHub workflow 保留原作业依赖和审计；Python 复用判定只识别可证明的归档差异；Git 对象提供不可变旧、新内容。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: 按先复现、再修实现、最后验证调用方的依赖拆为三步。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 形成当前阶段产物；outcome: succeeded；incorporated: 能接受已有两条真实归档差异，模板修改、普通 Todo 编辑、单方面改状态、归档路径错配和源码变动全部退回正常检查。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 本地回放了 #171 的 `2ea88b5..b690d26` 和 #172 的 `f5f6659..2b93134`。两者均只因 `TaskFlowDocs/todo.md` 被 `docs_only` 拒绝，移除该路径后通过。Todo 中的 `## Item template` 被 Smoke 读取，所以不能豁免整个文件。
- [Spec] `agent-skills:api-and-interface-design` | spec.md#Interfaces, Data Flow, and Contracts | GitHub workflow 保留原作业依赖和审计；Python 复用判定只识别可证明的归档差异；Git 对象提供不可变旧、新内容。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 锁定两个已有归档的重跑原因 | 按先复现、再修实现、最后验证调用方的依赖拆为三步。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — 回放真实提交并检查原有守卫 | 能接受已有两条真实归档差异，模板修改、普通 Todo 编辑、单方面改状态、归档路径错配和源码变动全部退回正常检查。

## Preconditions

- 当前分支基于已核实的远端 `main@a2b0afe`，在独立工作树执行。
- 已阅读 `CONTRIBUTING.md` 和 `CODE_STYLE.md`。承接用户确认的本地验收范围，等待 v1 计划批准后开始修改脚本。
- 范围为仓库自己的维护流程及已有发布工具。

## Plan Review

- Verdict: sound
- Coverage: 能接受已有两条真实归档差异，模板修改、普通 Todo 编辑、单方面改状态、归档路径错配和源码变动全部退回正常检查。
- Verifiability: 用原命令在隔离环境重现失败，修改后分别断言正反例及既有行为。
- Layer ownership: GitHub workflow 保留原作业依赖和审计；Python 复用判定只识别可证明的归档差异；Git 对象提供不可变旧、新内容。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-13 00:20 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 8e769c2410afa94f4ccaedad7df7323c07c1b784

## Repository Rule Checks

- host-coverage: not-applicable | 本任务仅修改仓库自己的 GitHub Actions 复用逻辑，五个 Agent 的入口、配置、安装及使用方式不变。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | `ci-reuse-test` 运行 `python3 tools/test-ci-reuse.py -v`，Todo 合并审计继续独立，三平台 smoke 仍受现有成功作业与相同基线保护。

## Steps

### Step 1 — 锁定两个已有归档的重跑原因

- Goal: 锁定两个已有归档的重跑原因。
- Dependencies: 经批准的 v1。
- Files: `tools/test-ci-reuse.py`、两段本地 Git 提交差异。
- Implementation checklist:
  - [x] 为 #171/#172 型归档写出旧版本会拒绝的回归，并为模板修改和普通待办修改加反例。
- Acceptance: 目标和预期结果具备可复核证据。
- Verification: 先执行 `python -B tools/test-ci-reuse.py` 保存失败。
- Rollback: 回退本步骤新增的行为和测试。
- Status: done

### Step 2 — 验证待办收束后再复用 CI

- Goal: 验证待办收束后再复用 CI。
- Dependencies: 完成 Step 1。
- Files: `tools/ci-reuse.py`、`tools/test-ci-reuse.py`。
- Implementation checklist:
  - [x] 在检查同仓、基线、祖先和真实成功作业之前保留现有比较，只有路径与新旧 Todo 都证明正式归档时放行。
- Acceptance: 目标和预期结果具备可复核证据。
- Verification: 运行 `python -B tools/test-ci-reuse.py`，覆盖缺失证据、模板改动和已有复用护栏。
- Rollback: 回退本步骤新增的行为和测试。
- Status: done

### Step 3 — 回放真实提交并检查原有守卫

- Goal: 回放真实提交并检查原有守卫。
- Dependencies: 完成 Step 2。
- Files: `tools/test-ci-reuse.py`、`.github/workflows/hooks.yml`。
- Implementation checklist:
  - [x] 运行既有直接测试及两个真实范围的回放，核对 GitHub 工作流仍运行 Todo 合并审计；明确区分本地回放和新上传的在线运行。
- Acceptance: 能接受已有两条真实归档差异，模板修改、普通 Todo 编辑、单方面改状态、归档路径错配和源码变动全部退回正常检查。
- Verification: 在两个独立 Git 范围执行新判定，检查 CI 配置、目录命名和零副作用。
- Rollback: 回退本步骤新增的行为和测试。
- Status: done

## Checkpoints

- v1 发布基线保持现有记录，完成后提交整个任务的可验证改动。

## Verification / Review

- 2026-12-13 Step 3: 完成两组真实 Git 与历史 CI 回放，确认不影响 Todo 合并审计。

- 2026-12-13 Step 2: 修复后 Python 的 12 个测试通过。

- 2026-12-13 Step 1: 记录修前失败和拒绝归档以外改动的反例。

- 修复前，归档正例在既有的完整复用调用链返回 false。修复后，python -B tools/test-ci-reuse.py 的 12 个测试全部通过。
- 使用本地 Git 复算 #171 和 #172 的完整归档差异，两者均可复用，反向恢复及包含实现改动的版本差异被拒绝。
- 用只读 GitHub 数据回放完整 prior-run 判定。#171 命中运行 48949935833，#172 命中运行 48941707270。两者都复用三个 smoke 作业；#172 的旧 release 作业跳过，保持不可复用。
- 模板改动、普通待办修改、缺失归档文件和附带其他待办变动均被测试拒绝。未创建新的在线试验 PR。

## Pull Request

- Summary 与 Scope 对应核验归档后的 CI 复用。TaskFlow traceability 记录 TF-20261110-8c4e24、本任务文件、目标 hkwuks/TaskFlow 和 main 基线 a2b0afe。
- Verification 对应本计划的本地结果、`git diff --check`、Skill 校验及即将运行的 GitHub Hooks。
- Review boundaries 对应本任务数据、验证边界及已核对的文件范围。用户确认将四个独立工作树的已验证修复一起提 PR，在通过 CI 后归档并合并。
- [PR #173 的 Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/49001772407) 在合并四项修复的代码提交 72f2305 上通过，包括 Ubuntu、macOS、Windows 冒烟、发布校验、场景评估及 Todo 合并审计。

## Change Log

- v1 编制复现、实现和回归顺序。

## Follow-ups

- 沿既有 Todo 保留后续在实际合入代码后的首次符合条件 PR 核对机会，当前验收采用用户确认的本地回放。

## Version History

- v1 — planning.
