# Plan — Copilot replay and diagnostic integration
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — 明确诊断隐私和验收。
- [Spec] Declared `agent-skills:spec-driven-development` — 规定事件和日志接口。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 拆分接线和验证步骤。
- [Test] Declared `agent-skills:test-driven-development` — 设计先失败后修复的断言。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Requirements | 明确诊断隐私、回放范围及验收标准。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 定义事件输入与诊断格式边界。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 安排接线、隐私和回放测试的顺序。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 设计先失败后修复及拒绝和放行测试。

## Preconditions

- 用户批准合成事件、Copilot 优先和保留日志格式，其他宿主保持不变。

## Plan Review

- Verdict: sound
- Coverage: 事件接线、日志隐私、正反例和跨宿主回归。
- Verifiability: 夹具检查日志、Hook 决策和禁用状态；真实宿主验证单列。
- Layer ownership: 插件自身 Hooks 和测试，不修改用户仓库默认规则。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 现有配置不变，运行跨宿主事件夹具。
- host-coverage/codex: Step 1 | 现有配置不变，运行跨宿主事件夹具。
- host-coverage/codebuddy: Step 1 | 现有配置不变，运行跨宿主事件夹具。
- host-coverage/dsh: Step 1 | 现有配置不变，运行跨宿主事件夹具。
- host-coverage/trae: Step 1 | 现有配置不变，运行跨宿主事件夹具。
- host-coverage/gemini: Step 1 | 现有配置不变，运行跨宿主事件夹具。
- host-coverage/copilot: Step 1 | 合成日志、隐私与允许和拒绝回放。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 无条件 ci-reuse-test 运行分类器触发保护；三平台 smoke 运行回放和诊断夹具。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-24 10:40 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: c62724d3e1ad4c3140a9c54be9154d346b587145

## Steps

- 先验证日志接线缺失，再补接线并运行诊断及宿主回放；最后记录验证边界。

### Step 1 — Implement and verify

- Goal: Copilot 诊断接线与合成回放。
- Dependencies: 官方事件格式及现有日志白名单。
- Files: hooks/hooks-copilot.json, hooks/test-diagnostic-log, hooks/test-host-parity?
- Implementation checklist:
  - [x] 接入 Copilot 会话与工具完成诊断事件。
  - [x] 验证合成允许、拒绝、只读及隐私场景。
- Acceptance: 允许、拒绝、隐私及配置检查通过。
- Verification: 运行诊断与跨宿主夹具，核对七个宿主配置。
- Rollback: 回退本任务接线和测试变更。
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

- CI 接入：两个回放脚本已分别由 Unix 与 Windows smoke 入口调用；新增始终执行的 `tools/test-ci-reuse.py` 断言三个相关路径触发 smoke，避免分类器错误跳过后无法自检。
- Windows Git Bash / Python: `tools/test-ci-reuse.py -v` 通过 16 项；分别检查三个路径均为 `smoke=true`。此项仅验证本地分类，不冒称线上 CI 已通过。
- CI 审查：2026-12-23 成功运行 51337084769 的 Windows smoke 执行约 19 分 31 秒，Ubuntu 约 3 分 10 秒，macOS 约 6 分 47 秒；作业之外另有排队时间。没有逐用例计时证据证明某项可安全删除。
- Windows Git Bash: `hooks/test-diagnostic-log` 先因缺少 Copilot 接线失败，接线后通过；覆盖关闭状态、异步写入、导出白名单、敏感字符串和不阻塞。
- Windows Git Bash: `hooks/test-host-parity` 通过；合成 Copilot 事件覆盖声明后放行、主工作树拦截和只读不拦截，以及补丁与路径变体。
- 当前验证直接调用 Hook，不证明 Copilot CLI 已发现、启动或执行它；其他宿主依靠既有夹具，不冒称真人会话验证。
- PR #182 的 Hooks run 51543115757 在提交 d306911 上通过 Ubuntu、macOS 和四个 Windows 作业，host-parity 与诊断夹具由各平台 smoke 运行；覆盖 Claude Code、Codex、CodeBuddy、dsh、Trae、Gemini 和 Copilot 的事件夹具，不等同于七个宿主的真人交互测试。

## Change Log

## Follow-ups

## Version History

- v1 — planning.
