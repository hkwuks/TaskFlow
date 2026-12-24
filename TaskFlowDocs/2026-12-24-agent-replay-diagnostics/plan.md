# Plan — Build two-layer fixture replay and diagnostic logging coverage for all supported
> Task version: v1
> Status: planning

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — 将测试把关与诊断排障分成可验收要求。
- [Spec] Declared `agent-skills:spec-driven-development` — 约束宿主边界、隐私与非阻塞。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 先协议盘点、再夹具和诊断、最后 CI 与宿主验证。
- [Test] Declared `agent-skills:test-driven-development` — 为七宿主设计先失败后修复及隐私回归。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Requirements | 区分质量门禁与真实运行诊断。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 固定诊断字段和宿主事件的适用边界。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 对协议、夹具、诊断和验证排序。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 要求先复现缺口并回归隐私。

## Preconditions

## Plan Review

- Verdict: sound
- Coverage: 七宿主按实际能力覆盖，缺乏可用宿主或 LLM 时不伪称真实宿主通过。
- Verifiability: 每个宿主正反例、日志字段和配置调用均有可执行断言；CI 与真实宿主覆盖分别报告。
- Layer ownership: 插件自身 hooks、诊断日志和 CI 测试，不改用户的 Agent 配置。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 检查官方事件配置、合成回放和诊断。
- host-coverage/codex: Step 1 | 检查官方事件配置、合成回放和诊断。
- host-coverage/codebuddy: Step 1 | 检查官方事件配置、合成回放和诊断。
- host-coverage/dsh: Step 1 | 检查桥接协议、合成回放和诊断。
- host-coverage/trae: Step 1 | 检查官方事件配置、合成回放和诊断。
- host-coverage/gemini: Step 1 | 检查官方事件配置、合成回放和诊断。
- host-coverage/copilot: Step 1 | 检查官方事件配置、合成回放和诊断。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 三平台 smoke 覆盖诊断与宿主回放，并保留 Windows 分片。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-24 17:23 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 612e406c0d132d45fd2577d3b41f5a9365200e2b

## Steps

先核实七宿主事件和现有诊断，再以可重复正反例补齐缺口，最后验证隐私、非阻塞和 CI 接线。

### Step 1 — Implement and verify

- Goal: 七宿主质量门禁与诊断接线，在各宿主的实际能力范围内工作。
- Dependencies: 各宿主官方 Hook 协议、现有诊断及回放实现。
- Files: hooks/、gemini/、skills/taskflow/references/runtime.md、.github/workflows/hooks.yml 及相应测试；按实际协议只修改需要的入口。
- Implementation checklist:
  - [x] Implement the approved change.
  - [x] Run focused verification.
- Acceptance: 七宿主的适用事件均有独立正反例及对应诊断断言，隐私和非阻塞通过；不支持的事件和真实宿主缺口有明确记录。
- Verification: 运行新回放夹具、诊断回归与宿主配置检查；三平台通过 CI，记录无模型的真实宿主验证结果及局限。
- Rollback: 回退本任务诊断接线、适配及夹具，保留原诊断与既有日志。
- Status: checking

## Checkpoints

## Verification / Review

- Windows Git Bash: `hooks/test-agent-replay` passed seven synthetic host cases, including missing-stage denial, declared-stage allowance, read/unrelated-path allowance, opt-in diagnostics and synthetic-secret exclusion.
- Windows Python: `tools/test-agent-replay-config.py -v` passed 4 tests, executing each configured host gate and diagnostic command; the Gemini Windows diagnostic launcher was also exercised. The dsh configuration uses the documented bridge variable substitution. These are configured-command simulations, not live host sessions.
- Windows Git Bash: `hooks/test-diagnostic-log` passed, including Gemini `AfterTool` regression, disabled logging, redaction, export and nonblocking behavior; `hooks/test-gemini-package` passed platform package checks.
- Windows Python: `tools/test-ci-reuse.py` passed 22 tests, including impact classification for the replay and diagnostic paths. `git diff --check` and Bash syntax checks passed.
- Claude Code's installed CLI validated the plugin manifest only; no claim is made that it ran the hooks. No live hook interaction was verified for the seven hosts. Three-platform CI is configured but has not yet run for this change.

## Change Log

## Follow-ups

## Version History

- v1 — planning.
