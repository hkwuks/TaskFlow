# Plan — Fix Copilot catalog quality gates and complete official submission
> Task version: v1
> Status: planning

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

- PR #185 的 CI 和工作树提示修复独立进行，可能同时修改主 Skill；合并前必须核对并保留双方变更。
- 官方目录投稿：https://github.com/github/awesome-copilot/issues/7454

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 依据目录回执拆解四项阻断。
- [Spec] Declared `agent-skills:source-driven-development` — 使用官方插件规范确定标准清单和 Hook 位置。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 划分实现、真实验证和投稿。
- [Test] Declared `agent-skills:test-driven-development` — 先复现门禁，再回归七宿主与官方校验。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 将投稿失败拆分为可复现要求。
- [Spec] `agent-skills:source-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 固定官方格式和版本流转。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 按安装器与宿主验证排序。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 指定真实工具及负向回归。

## Preconditions

## Plan Review

- Verdict: sound
- Coverage: 标准插件、七个宿主、发行版本、目录投稿与未完成的人工审核分开。
- Verifiability: Vally、Copilot CLI、三平台 CI、官方 intake 可独立核对。
- Layer ownership: 本仓库插件格式、测试及发布；外部目录维护者决定最终收录。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | Skill 回归和配置回放。
- host-coverage/codex: Step 1 | Skill 回归和配置回放。
- host-coverage/codebuddy: Step 1 | Skill 回归和配置回放。
- host-coverage/dsh: Step 1 | Skill 回归和桥接回放。
- host-coverage/trae: Step 1 | Skill 回归和配置回放。
- host-coverage/gemini: Step 1 | Skill、配置和打包回归。
- host-coverage/copilot: Step 1 | 真实 CLI 发现、Hook 与官方质量门。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 三平台 smoke、七宿主回放和收录门禁。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-25 11:30 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: b109b864d1fe34be180325b64611a981077a3702

## Steps

### Step 1 — Implement and verify

- Goal: 修复 Copilot 清单和 Skill 行数，保持七宿主功能。
- Dependencies: 官方 Agent Plugins 标准、Copilot CLI、Vally 及现有发布脚本。
- Files: plugin.json、Copilot Hook、skills/taskflow、hooks、tools、发行和安装文档及相关测试。
- Implementation checklist:
  - [x] Implement the approved change.
  - [x] Run focused verification; three-platform CI remains pending on the PR.
- Acceptance: Skill 小于 500 行且规则保留，标准清单及版本同步，Copilot Hook 被正确发现，七宿主不退化。
- Verification: 官方 CLI 和 Vally、本地配置/事件回归、版本检查与三平台 CI。
- Rollback: 回退清单、Hook 布局和文档迁移。
- Status: in_progress

## Checkpoints

## Verification / Review

- Official Agent Plugins 1.0 schema validated against the new root manifest.
- Vally 0.23.0 passed specification and reference checks; the main Skill contains 492 lines.
- Copilot CLI 1.0.129 installed the isolated package and discovered its Skill and namespaced hook file. This does not prove a live model session executed the hooks.
- Seven-host configured-event replay passed, including the Copilot Windows PowerShell command; CI path classification passed all 22 tests.
- Release prepare and version-drift negative checks passed in an isolated fixture. Three-platform CI and live Copilot session acceptance remain outstanding.

## Change Log

## Follow-ups

- 合并后按 RELEASE.md 发布准确提交；更新原投稿的版本及 SHA，再触发 intake。外部维护者审核与最终收录不是本仓库能保证的。

## Version History

- v1 — planning.
