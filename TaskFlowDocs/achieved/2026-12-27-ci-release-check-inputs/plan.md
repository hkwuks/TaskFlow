# Plan — 发版检查只复用同输入结果
> Task version: v2
> Status: completed

## Related Tasks

- TF-20261227-95f7d7：本任务收紧该项中依赖 Git 文件树之外输入的发版检查。

## Version Inheritance

- Replaced scope: v1 一律重跑改成证明标签、分支和文件相同才复用。保留已有其他 CI 复用规则及发版边界。
- prd.md:5 | revised | prd.md#Goal | 从一律重跑改成有条件复用。
- prd.md:17 | revised | prd.md#Requirements | 增加实际输入凭据。
- prd.md:19 | revised | prd.md#Requirements | 同输入且实跑才复用。
- prd.md:20 | revised | prd.md#Requirements | 保留其他 CI 规则并收紧有证据的发版条件。
- prd.md:22 | revised | prd.md#Acceptance Criteria | 覆盖同输入可复用与输入不同必重跑。
- prd.md:31 | retained | prd.md#Out of Scope
- plan.md:54 | revised | plan.md#Step 1 — Verify release inputs before reusing | 用条件复用取代一律重跑。
- plan.md:60 | revised | plan.md#Step 1 — Verify release inputs before reusing | 加入同输入的成功用例。
- plan.md:61 | revised | plan.md#Step 1 — Verify release inputs before reusing | 保留检查并补足规则。
- plan.md:62 | revised | plan.md#Step 1 — Verify release inputs before reusing | 证据相同才允许复用。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 从脚本确认标签和历史是独立输入。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 用实际 Git 输入凭据保留有条件的复用。
- [Test] Declared `agent-skills:test-driven-development` — 比较同输入和标签/分支不匹配的对照用例。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 找到不在文件树里的输入。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Verify release inputs before reusing | 界定输入一致的证据和失败回退。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 1 — Verify release inputs before reusing | 测试与当前相同的输入可复用，缺证据绝不复用。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/codex: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/codebuddy: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/dsh: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/trae: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/gemini: Step 1 | 保持宿主发版检查选中后运行。
- host-coverage/copilot: Step 1 | 保持宿主发版检查选中后运行。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 验证发版门控和复用输出。

## Plan Review

- Verdict: sound
- Coverage: 分类不变，发版检查有同输入证据可复用。
- Verifiability: 验证标签、分支、脚本和上传证据正反例。
- Layer ownership: workflow 负责执行，复用脚本只输出可复用组。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-27 22:54 +0800
- Approved version: v2
- Approved scope: PRD / Plan
- Approved repository checks: 4fce7f5d63537bcc35f04cce01ec1a32c45185e4

## Steps

### Step 1 — Verify release inputs before reusing

- Goal: 同一文件、标签和分支上跑完的发版检查可复用。
- Dependencies: 受校验的同仓 PR Hooks workflow 与本次运行 artifact。
- Files: 发版检查、workflow、CI 复用脚本和回归测试。
- Implementation checklist:
  - [x] 新增标签/分支变化与同输入的测试。
  - [x] 采集后比对发版检查专用输入，并验证实际成功证据。
- Acceptance: 同输入、脚本不变且真实通过才复用，否则运行。
- Verification: 测试复用和发版快照，解析 workflow。
- Rollback: 回退本任务 v2 提交。
- Status: done

## Verification / Review

- host-coverage/claude-code: verified | reference/host-verification.md
- host-coverage/codex: verified | reference/host-verification.md
- host-coverage/codebuddy: verified | reference/host-verification.md
- host-coverage/dsh: verified | reference/host-verification.md
- host-coverage/trae: verified | reference/host-verification.md
- host-coverage/gemini: verified | reference/host-verification.md
- host-coverage/copilot: verified | reference/host-verification.md

- [PR #189 的 Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/52127272480) 已通过 Ubuntu、macOS 和 Windows 作业。发版检查真实执行，实际 Git 文件树及带注释标签与 PR 对应，并成功上传输入凭据。

- PR 模板映射：Summary 对应 PRD Goal；TaskFlow traceability 对应 Related Tasks 与 Step 1，目标为 hkwuks/TaskFlow 的 main；Verification 对应本节；Review boundaries 对应 PRD 的范围和回归条件。

- v2：先用同输入仍不复用的回归用例跑红。修改后 26 项 CI 复用测试与 7 项本地证据测试通过。
- 真实 Git 夹具验证缺标签、标签注释对象变化、同名分支及旧 SHA 固定，只有受支持且相同的输入能形成可复用证据。
- 实际 workflow YAML 与本地普通发版检查均通过。

- 红灯：旧 workflow 存在 `reuse_release` 门控，可把选中的发版检查跳过。
- 绿灯：25 项复用测试、7 项本地 CI 凭据测试通过；解析 workflow 验证无复用门控且仍完整 fetch Git 历史，main 与发版路径分类仍选中检查；Todo 审计不受影响。
- 本轮未在 GitHub 跑三平台矩阵，也未推送或发布。

## Version History

- v1 — planning.
