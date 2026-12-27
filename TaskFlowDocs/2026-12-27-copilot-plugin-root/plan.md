# Plan — 隔离 Copilot 插件发布目录并恢复 Codex hooks 注册
> Task version: v1
> Status: checking

## Spec Pointers

- `spec.md`

## Related Tasks

- TF-20261225-3c21cc 负责官方投稿；本任务单独修 Codex 回归。

## Skills / Tools Used
- [PRD] Declared `agent-skills:debugging-and-error-recovery` — 核对并应用到当前任务。
- [Spec] Declared `agent-skills:source-driven-development` — 核对并应用到当前任务。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 核对并应用到当前任务。

- [Test] Declared `agent-skills:test-driven-development` - Check standalone layout and config, not only source.

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 核对实际发布及宿主行为。
- [Spec] `agent-skills:source-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 核对实际发布及宿主行为。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Implement and verify | 核对实际发布及宿主行为。

- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | Check standalone build against the observed regression.

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 1 | 验证配置回放及入口。
- host-coverage/codex: Step 1 | 验证配置回放及入口。
- host-coverage/codebuddy: Step 1 | 验证配置回放及入口。
- host-coverage/dsh: Step 1 | 验证配置回放及入口。
- host-coverage/trae: Step 1 | 验证配置回放及入口。
- host-coverage/gemini: Step 1 | 验证配置回放及入口。
- host-coverage/copilot: Step 1 | 验证配置回放及入口。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | 检查配置和发行。

## Plan Review

- Verdict: sound
- Coverage: 打包、版本、安装与回归。
- Verifiability: 独立包、配置回放及发布检查。
- Layer ownership: 插件发布及本仓库的发行工具。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-27 15:18 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 1ec891bdb676ba6e1fe1a813e0e8971202b4b9fd

## Steps

### Step 1 — Implement and verify

- Goal: 打包隔离及 Codex 发现恢复。
- Dependencies: Copilot 子目录安装、现有发布流程。
- Files: Copilot 插件目录及 marketplace、发行工具、安装说明。
- Implementation checklist:
  - [x] 打包迁移。
  - [x] 验证独立包、发行与回归。
- Acceptance: 没有根 Copilot 清单，现有标签策略与安装标识保留。
- Verification: 配置回放、包内执行与 release 检查。
- Rollback: 回退本任务变更，不改旧发布。
- Status: done

## Verification / Review

- host-coverage/claude-code: verified | Seven-host configuration replay and release manifest check; existing hook entry unchanged.
- host-coverage/codex: verified | Windows VS Code SDK 0.170.0 hooks/list: 0 before isolation, 13 after.
- host-coverage/codebuddy: verified | Configuration replay and release manifest check; existing hook entry unchanged.
- host-coverage/dsh: verified | Configuration replay and Ubuntu/macOS smoke checks of its wiring; existing hook entry unchanged.
- host-coverage/trae: verified | Configuration replay and Ubuntu/macOS smoke checks of its wiring; existing hook entry unchanged.
- host-coverage/gemini: verified | Configuration replay, Windows/Linux/macOS archive build, and archive entry inspection; existing release route unchanged.
- host-coverage/copilot: verified | CLI 1.0.129 installed one Skill from the dedicated local package; its packaged Windows SessionStart command ran.

- Codex VS Code SDK 0.170.0：用独立配置安装同一插件，唯一变量是根目录 Copilot 清单；`hooks/list` 从 0 条 TaskFlow 配置恢复到 13 条。
- Copilot CLI 1.0.129：通过本地 marketplace 安装，实际入口为独立目录，发现 1 个 Skill；单独执行包内 Windows SessionStart 命令成功。未启动在线模型会话。
- 配置回放 6 项、CI 复用 23 项通过；release-check、release-version 相关断言通过；Git 子树首次组装和替换均与共享源码树一致。
- VS Code 无异步提问控件独立于 TaskFlow：本机 Agent Host 把异步事件映射为 Markdown；同步 RPC 有单独处理器。参见 https://github.com/microsoft/vscode/issues/336509 。
- 发布请求已授权提交修复 PR；不覆盖本机安装、不改旧标签，不更改官方投稿。
- 代码提交 `9923c0f` 的 [Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/52078009637) 通过 Ubuntu、macOS 以及 Windows 全部分片。首轮 macOS 的 cwd-less 断言因 `grep -q` 提前关闭管道误报；修正仅涉及测试，真实 Hook 用例通过。
- PR 模板映射：Summary 对应 Goal；TaskFlow traceability 对应本任务与 Scope（base: `main`, repo: `hkwuks/TaskFlow`）；Verification 对应本节；Review boundaries 对应限制与 Follow-ups。

## Change Log

## Follow-ups

## Version History

- v1 — planning.
