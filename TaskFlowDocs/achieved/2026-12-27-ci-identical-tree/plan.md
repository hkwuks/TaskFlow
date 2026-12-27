# Plan — 主分支复用同一 Git 树的 PR CI
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

- [实际跑完的 macOS 作业](https://github.com/hkwuks/TaskFlow/actions/runs/52079552510/job/161032902769)。
- [合并后的 Hooks 检查](https://github.com/hkwuks/TaskFlow/actions/runs/52110740682)。

## Related Tasks

- TF-20261227-eced2c：本任务由该修复合并后的 CI 复用缺口触发。
- TF-20261217-341703：沿用原有主分支保守复用的基础，不重写整个策略。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 比较真实 checkout、Git 树和拒绝分支。
- [Spec] Declared `agent-skills:ci-cd-and-automation` — 把实际树证据交给受校验的 workflow，保留缺证据即重跑的边界。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 先锁定回归，再替换同树合并的凭据判定。
- [Test] Declared `agent-skills:test-driven-development` — 先添加同树成功与应拒绝的对照用例。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Problem | 定位同一 Git 树仍未复用的触发路径。
- [Spec] `agent-skills:ci-cd-and-automation` | spec.md#Interfaces, Data Flow, and Contracts | 将可信证据与可变判定脚本分离。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Record and verify the tested Git tree | 区分发布、规划、实现和 CI 验证。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 写明确的正反测试。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。
- host-coverage/codex: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。
- host-coverage/codebuddy: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。
- host-coverage/dsh: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。
- host-coverage/trae: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。
- host-coverage/gemini: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。
- host-coverage/copilot: Step 1 | 检查窗口变化只影响 CI 调度，不改宿主接线。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 记录实际检出对象并保留现有 job 调度。

## Plan Review

- Verdict: sound
- Coverage: 同树复用、信任边界及保守重跑。
- Verifiability: 正反测试及确切的真实 CI 证据。
- Layer ownership: CI workflow 记录证据，现有脚本判定复用。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-27 21:49 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 00662d4495cb4ddfcad38b2b0f8234a44f9b5f05

## Steps

### Step 1 — Record and verify the tested Git tree

- Goal: main 只复用已证明同树、已通过的 PR 检查。
- Dependencies: 现有 Hooks workflow、GitHub Actions 已归档的执行证据。
- Files: `.github/workflows/hooks.yml`, `tools/ci-reuse.py`, `tools/test-ci-reuse.py`、`CONTRIBUTING.md`。
- Implementation checklist:
  - [x] 添加同树和拒绝情形的回归测试。
  - [x] 用可信检出树替代脚本自报证据，保留失败回退和其他路线。
  - [x] 运行复用测试和 workflow 语法检查。
- Acceptance: 按 PRD 正反条件验证；不搭载在 v1.3.16 发布提交。
- Verification: `python tools/test-ci-reuse.py` 与 workflow YAML 解析。
- Rollback: 回退本任务，恢复现有的保守重跑。
- Status: done

## Verification / Review

- host-coverage/claude-code: verified | reference/host-verification.md
- host-coverage/codex: verified | reference/host-verification.md
- host-coverage/codebuddy: verified | reference/host-verification.md
- host-coverage/dsh: verified | reference/host-verification.md
- host-coverage/trae: verified | reference/host-verification.md
- host-coverage/gemini: verified | reference/host-verification.md
- host-coverage/copilot: verified | reference/host-verification.md

- [PR Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/52118617044) 覆盖 code commit `cc971f9` 的 Ubuntu、macOS 和 Windows 作业，全部通过。GitHub 生成的发布前 Git 树凭据与实际 PR 文件树相同。
- PR 模板映射：Summary 见 Goal；TaskFlow traceability 见 Related Tasks/Step 1，remote 为 hkwuks/TaskFlow，base 为 main；Verification 见本节；Review boundaries 见 Spec 的不变量与 Follow-ups。

- 修改前基线：现有复用测试 23 项通过；新增用例先复现同树仍不复用。
- 修改后：复用测试 24 项、Windows 本地证据测试 7 项通过。解析实际 workflow 并执行其中的 Git 树记录代码，记录与当前 checkout 一致。
- 已执行的远端作业步骤才能用于同树合并复用；仅依赖 owner-attested 本地结果而跳过实际执行的步骤不会被当成远端实跑。

## Follow-ups

- 如需改变发布提交的 CI 跳过规则，单独确认，不在本次扩大范围。

## Version History

- v1 — planning.
