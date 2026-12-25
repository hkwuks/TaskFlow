# Plan — 统一 Gemini 配置与 Release 附件标签
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — 将统一目录与标签需求落到验收条件。
- [Spec] Declared `agent-skills:spec-driven-development` — 明确包内布局和扩展标识不变。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 将迁移、引用更新和七宿主回归归入步骤。
- [Test] Declared `agent-skills:test-driven-development` — 用打包与版本检查验证迁移。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Acceptance Criteria | 固定平台选择和打包验收。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Design Decisions and Alternatives | 固定迁移位置与标识不变。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 明确迁移、测试和回退。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 指定失效引用与三平台包测试。

## Preconditions

## Plan Review

- Verdict: sound
- Coverage: 保留共享 hooks 与其他六个宿主；仅 Gemini 打包和发行路径调整。
- Verifiability: 验证三平台附件名称与内容、包内配置及现有多宿主回归；真实安装器验证作为未完成项报告。
- Layer ownership: 插件构建、发行文档和测试。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 原配置不变，验证宿主配置和回放。
- host-coverage/codex: Step 1 | 原配置不变，验证宿主配置和回放。
- host-coverage/codebuddy: Step 1 | 原配置不变，验证宿主配置和回放。
- host-coverage/dsh: Step 1 | 原配置不变，验证宿主配置和桥接回放。
- host-coverage/trae: Step 1 | 原配置不变，验证宿主配置和回放。
- host-coverage/gemini: Step 1 | 验证三个平台打包、原生路径及 Hook 配置。
- host-coverage/copilot: Step 1 | 原配置不变，验证宿主配置和回放。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 三平台 smoke 及七宿主配置回放。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-25 10:18 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 055be86ab077db55f87dc3d70347bba611e69edc

## Steps

### Step 1 — Implement and verify

- Goal: 合并 Gemini 配置到各 Agent 共用的结构，同时为 Release 附件加可读标签。
- Dependencies: Gemini 自身清单和平台 Hook 的打包格式，GitHub Release 附件标签。
- Files: gemini/、.gemini-plugin/、hooks/、tools/、RELEASE.md、双语 README 和测试；同步版本检查与 CI 分类。
- Implementation checklist:
  - [x] Implement the approved change.
  - [x] Run focused verification.
- Acceptance: 仓库不再有顶层 gemini/；包内 Gemini 布局与版本不变；附件原有文件名和扩展名不变，GitHub 展示标签包含 Gemini 及平台；其余 Agent Hook 不变。
- Verification: 三平台打包、版本一致性、配置回放和 CI 影响分类；发布标签只验证生成命令，不改既有 Release。
- Rollback: 整体回退路径迁移及相关引用。
- Status: done

## Checkpoints

## Verification / Review

- host-coverage/claude-code: verified | reference/host-results.md
- host-coverage/codex: verified | reference/host-results.md
- host-coverage/codebuddy: verified | reference/host-results.md
- host-coverage/dsh: verified | reference/host-results.md
- host-coverage/trae: verified | reference/host-results.md
- host-coverage/gemini: verified | reference/host-results.md
- host-coverage/copilot: verified | reference/host-results.md

- 2026-12-25 Step 1: PR #184 Hooks passed on Ubuntu, macOS and Windows; live Gemini interaction and online asset label appearance remain unverified

- Windows Git Bash `hooks/test-gemini-package`：三平台打包、扩展布局、Hook 与版本不一致拒绝通过。
- Windows Python `tools/test-agent-replay-config.py -v`：七宿主配置、守卫及日志回放 4 项通过；仅模拟命令，不代表真实宿主交互。
- Windows Python `tools/test-ci-reuse.py`：22 项通过。`hooks/release-check .` 和 `git diff --check` 通过。
- GitHub 附件标签语法已查阅官方 CLI 文档，未对线上 Release 执行改动或验证页面显示；CI 三平台结果待 PR 运行。
- PR 模板 `.github/pull_request_template.md`：正文填写摘要、任务、范围、基线与目标仓库；列出本地验证和 CI 待完成状态，以及未测试的真实宿主和线上标签显示。

## Change Log

- 用户调整方向：保留 Release，取消直接从仓库安装的目标；附件名称体现 Gemini。
- 用户确认使用附件显示标签，并要求去掉单独的顶层 Gemini 目录。

## Follow-ups

## Version History

- v1 — planning.
