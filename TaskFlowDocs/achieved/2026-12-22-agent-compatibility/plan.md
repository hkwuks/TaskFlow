# Plan — 扩展 Agent 兼容并检查现有 Agent 最新版
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

- `reference/host-audit.md` — 七宿主版本、官方依据和真实宿主缺口。

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — purpose: 拆分需求与验收；outcome: succeeded；incorporated: prd.md Requirements。
- [Spec] Declared `agent-skills:spec-driven-development` — purpose: 明确适配边界；outcome: succeeded；incorporated: spec.md Architecture Boundaries and Responsibilities。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 拆分实施步骤；outcome: succeeded；incorporated: plan.md Steps。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 先复现事件拒绝及放行，再验证实现；outcome: succeeded；incorporated: Step 2 验证。
- 规则：TaskFlowDocs/repository-docs/index.md 路由至 LICENSE、CONTRIBUTING.md、CODE_STYLE.md；保持现有宿主覆盖，新增表面加入三平台 CI，双语说明一致，不添加未经批准的兼容层或依赖。

## Preconditions

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 核验最新版事件、运行现有夹具并记录结果和真实宿主限制。
- host-coverage/codex: Step 3 | 核验最新版事件、运行现有夹具并记录结果和真实宿主限制。
- host-coverage/codebuddy: Step 3 | 核验最新版事件、运行现有夹具并记录结果和真实宿主限制。
- host-coverage/dsh: Step 3 | 核验最新版插件桥、运行现有夹具并记录结果和真实宿主限制。
- host-coverage/trae: Step 3 | 核验最新版事件、运行现有夹具并记录结果和真实宿主限制。
- host-coverage/gemini: Step 3 | 检查扩展安装、事件夹具及真实宿主限制。
- host-coverage/copilot: Step 3 | 检查插件安装、事件夹具及真实宿主限制。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 在三平台运行新增宿主事件夹具和现有回归。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Requirements | 将七宿主目标拆成安装、流程、版本审计和真实宿主缺口四项需求。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Architecture Boundaries and Responsibilities | 区分共享核心与各宿主事件转换职责。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 审计宿主契约和已有接入 | 按契约审计、新宿主接入和七宿主验收排序并分别写验证与回退。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 2 — 新增 Gemini CLI 和 Copilot 接入 | 增加事件拒绝、放行和错误路径的宿主契约测试。

## Plan Review

- Verdict: sound
- Coverage: 七宿主安装、事件、工作流及回退；现有版本风险逐项审计。
- Verifiability: 配置加载、事件请求和响应的真实宿主或契约夹具；明确标记未实测。
- Layer ownership: 宿主适配边界转换，核心规则继续共享。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-22 14:10 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 21e84edeef520b2033920b7cb9252cc5d8ebe782

## Steps

### Step 1 — 审计宿主契约和已有接入

- Goal: 锁定七宿主版本、官方契约、现有能力与缺口，修复现有宿主确认的缺陷。
- Dependencies: 计划批准。
- Files: 现有宿主配置、运行时文档、测试及相关共享 hooks。
- Implementation checklist:
  - [x] 逐项核对五个已有宿主版本、安装和事件契约，记录可复现问题。
  - [x] 修复经确认的问题并验证其他宿主不回归。
- Acceptance: 每个宿主列明版本、证据、结果和已知限制。
- Verification: 现有 host-parity 与宿主特定测试，真实宿主可用时运行。
- Rollback: 撤回对应适配改动和测试。
- Status: done

### Step 2 — 新增 Gemini CLI 和 Copilot 接入

- Goal: 提供安装、阶段提示、工具门控和回退。
- Dependencies: Step 1 及宿主事件映射。
- Files: 新宿主配置、必要事件转换、现有 hooks、测试、双语 README 和 runtime.md。
- Implementation checklist:
  - [x] 实现 Gemini BeforeTool/AfterTool 与 Copilot 原生事件、输入和输出的转换或等价接入。
  - [x] 覆盖任务写入拒绝、放行、非任务写入、错误与不可观测入口。
  - [x] 核对 Copilot CLI 和云端的实际可用范围，记录依据及替代。
- Acceptance: 两个宿主加载流程并在可支持的入口正确运行门控。
- Verification: 按官方契约的输入输出夹具，以及可运行的真实宿主检查。
- Rollback: 移除新增宿主配置与适配，不改动已有宿主事实。
- Status: done

### Step 3 — 七宿主和三平台验收

- Goal: 验证新增表面及既有宿主，记录未能真实运行的缺口。
- Dependencies: Steps 1–2。
- Files: CI、测试、runtime.md、任务验证记录。
- Implementation checklist:
  - [x] CI 覆盖新增配置及关键事件，Linux、macOS、Windows 运行。
  - [x] 逐个记录 Claude Code、Codex、CodeBuddy、dsh、Trae、Gemini、Copilot 的测试及限制。
- Acceptance: 全部自动化通过；不能实测的项目明确标注，不冒充实测。
- Verification: hooks 工作流和适用的真实宿主试验。
- Rollback: 恢复对应测试和 CI 变更。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-22: `bash hooks/test-host-parity <temporary-fixture>` passed on Windows Git Bash, covering all existing host contracts plus Gemini and Copilot denial, alternate paths, and raw patches.
- `bash hooks/test-gemini-package <temporary-directory>` passed, including platform configuration, packaged gate, and refusal to overwrite. A path containing spaces was also tested.
- `bash hooks/test-repository-rule-checks <temporary-fixture>` passed both seven-host rule checks. `bash -n` passed for each changed shell entry point; `git diff --check` passed; `bash hooks/release-check .` passed.
- Actual latest-version host installations, execution, gaps, and official sources are recorded in `reference/host-audit.md`. dsh initially failed to activate due to missing bridge and protocol packages; a freshly installed candidate with both dependencies activated successfully. Gemini extension installation and Copilot SessionStart were observed in actual CLIs; authenticated Gemini conversation, Copilot actual write-hook invocation, and Trae execution were not observed.
- The new host-parity cases are owned by the host event adapter: they exercise native request and response shapes, rather than weakening existing expectations. Gemini package fixtures check the separate extension package layout required by that host.
- Gemini extension root is passed as hook environment data rather than interpolated into shell source; the packaged Windows launcher regression passed. Gemini CLI 0.74.1 recursively hydrates hook environment values and passes them to the spawned hook process.
- Initial Ubuntu CI failed because both hook inventory documents omitted the new files; both inventories were updated and locally checked against the actual hooks directory.
- GitHub Actions run https://github.com/hkwuks/TaskFlow/actions/runs/51000470671 passed on Ubuntu, macOS, and Windows for commit `42bc9c8`; macOS passed after an initial runner-allocation cancellation and a single-job retry. Release, evals, CI reuse, and Todo merge checks also passed.


- host-coverage/claude-code: verified | reference/host-audit.md
- host-coverage/codex: verified | reference/host-audit.md
- host-coverage/codebuddy: verified | reference/host-audit.md
- host-coverage/dsh: verified | reference/host-audit.md
- host-coverage/trae: verified | reference/host-audit.md
- host-coverage/gemini: verified | reference/host-audit.md
- host-coverage/copilot: verified | reference/host-audit.md

Evidence distinguishes fixture coverage, installed-host checks, and unverified real-session paths.

## Change Log

## Follow-ups

## Version History

- v1 — planning.
