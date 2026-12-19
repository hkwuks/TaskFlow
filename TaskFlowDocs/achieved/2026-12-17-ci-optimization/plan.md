# Plan — CI 安全复用与耗时优化
> Task version: v1
> Status: completed

## Spec Pointers
- `spec.md`

## Reference Pointers
- `.github/workflows/hooks.yml`、`tools/ci-reuse.py`、`tools/workflow-affected`

## Skills / Tools Used
- [PRD] Declared `agent-skills:spec-driven-development` — 将目标拆分为验收条款。
- [Spec] Declared `agent-skills:spec-driven-development` — 明确失败时回退。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 将复用拆为可验证步骤。
- [Test] Declared `agent-skills:test-driven-development` — 先验证拒绝错误复用的反例。

## Capability Contributions
- [PRD] `agent-skills:spec-driven-development` | prd.md#Acceptance Criteria | 明确正反例及耗时证据。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Contract | 明确可信输入与安全回退。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 分离分类、复用和耗时评估。
- [Test] `agent-skills:test-driven-development` | plan.md#Test Design | 先写不安全复用反例并验证红绿。

## Test Design
- 对失败、未知、冲突、非祖先、工作流改动与多个推送先写失败测试，再实现并验证；正例覆盖实际发布和合并提交。
## Repository Rule Checks

- host-coverage: not-applicable | 此任务仅调整仓库 CI，不改变五宿主插件入口。

## Repository Asset Checks
- CI: uses | .github/workflows/hooks.yml | 验证 push、PR 与 ci-reuse-test，执行针对性测试。

## Plan Review
- Verdict: sound
- Coverage: 发布、合并、回退和 Windows 耗时。
- Verifiability: 基于真实提交和正反例测试。
- Layer ownership: 工作流决定运行与复用，不删除业务测试。

## Approval
- Status: approved
- Approved by: user
- Approved at: 2026-12-17 18:37 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 3a785362664b9492e38e95009c8347deccf16890

## Steps

先验证可信基线，再实现复用，最后评估并行。

### Step 1 — 发布提交的安全分类
- Goal: 验证成功基线并按实际输入分类。
- Dependencies: 用户确认的方案。
- Files: 复用与分类代码及测试。
- Implementation checklist:
  - [x] 测试发布差异及未知、失败和缺失证据的回退。
  - [x] 实现并验证安全分类。
- Acceptance: 无法证明时全量运行。
- Verification: 针对性测试和历史提交回放。
- Rollback: 恢复 main 全量策略。
- Status: done

### Step 2 — 合并结果复用
- Goal: 仅复用覆盖实际合并输入的成功 PR 作业。
- Dependencies: Step 1。
- Files: 工作流、复用代码与测试。
- Implementation checklist:
  - [x] 测试合并、冲突、多提交、失败及证据缺失。
  - [x] 集成工作流并保留 Todo 审计。
- Acceptance: 无法证明时全量运行。
- Verification: 目标测试与实际 CI。
- Rollback: 恢复 main 全量策略。
- Status: done

### Step 3 — Windows 耗时评估
- Goal: 测量并评估安全并行，不删除测试。
- Dependencies: Step 2。
- Files: Windows smoke 及必要工作流。
- Implementation checklist:
  - [x] 回看 Windows CI 日志分段耗时；尚未证明所有 fixture 的并行隔离，暂不启用并行。
  - [x] 核对验收和回退；未知或不符合条件回退全量。
- Acceptance: 覆盖不降低；证据不足不启用并行。
- Verification: 阶段日志与针对性验证。
- Rollback: 恢复串行。
- Status: done

## Verification / Review
- 2026-12-19 合并前审查：核对精确基线、双亲合并及树一致性、失败关闭、作业身份和测试；未发现阻断问题。最新 PR 三平台及其余检查均通过；macOS 因运行器容量取消后单作业重跑通过。

- 2026-12-17 Step 3: Windows timing reviewed; parallelism deferred until fixture isolation is demonstrated.

- 2026-12-17 Step 2: PR CI passed; historical merge replay verified.
- Draft PR CI 50035216081 已通过：Windows 19分57秒、macOS 6分16秒、Ubuntu 2分19秒，复用测试、release、evals 和 Todo 审计通过。

- 2026-12-17 Step 1: Focused tests and release replay passed.
- `python -B tools/test-ci-reuse.py`：15 项通过，覆盖精确基线、失败、缺失、异常、非元数据路径、非双亲合并和冲突。
- 工作流 YAML 解析和 `git diff --check` 通过；GitHub Actions 已验证 PR 事件，新增 push 分支通过历史回放验证，尚未在真实 push 事件中运行。
- 真实合并 c510f48 回放命中 PR CI 50016901998，复用 smoke、release、evals。
- 真实发布 fb687f5 回放命中 main CI 50020720016，复用 smoke、evals，保留 release。
- Windows 旧 CI 50016901998：09:08:25 至 09:20:03 先后运行多个 fixture；远程 Todo 到 09:22:34；开放 stdin 检查 36 秒。没有证明共享环境和资源完全隔离，暂不并行。

## Change Log
- v1：依据用户同意的方案拟定计划。

## Follow-ups

## Version History
- v1 — planning.
