# Plan — Optimize CI latency with isolated parallel Windows tests and verifiable local-re
> Task version: v1
> Status: in_progress

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — 将用户对覆盖和可信复用的要求转为可验收条件。
- [Spec] Declared `agent-skills:spec-driven-development` — 约束分片、复用和失败回退。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 分开独立的并行优化与依赖信任决策的本地复用。
- [Test] Declared `agent-skills:test-driven-development` — 设计缺失分片与失败不能复用的回归测试。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Requirements | 明确保留覆盖和不可验证时照常运行。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 约定独立 Windows 任务与复用条件。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Steps | 安排先核验依赖再分片和测试。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 规定分片缺失与失败反例。
## Preconditions

## Plan Review

- Verdict: sound
- Coverage: 保留各平台检查，不改变插件宿主入口；本地与 CI 使用同一保守影响判断，并允许用户信任本人上传的本机执行结果。
- Verifiability: 验证全部分片的退出状态、各类不可复用反例及工作流连接。
- Layer ownership: 仓库 CI 和测试，不变更插件运行行为。

## Repository Rule Checks

- host-coverage: not-applicable | 仅调整仓库 CI 和测试运行顺序，不修改插件的宿主接口。

## Repository Asset Checks

- CI: uses | .github/workflows/hooks.yml | GitHub 托管 Windows 核心、夹具及远端 Todo 作业分片和保守复用。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-24 11:10 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 190fb8004be056a901b50cecc6227bc2fdf62fd3

## Steps

- 先添加分片复用的失败测试，再拆分 Windows 执行并验证覆盖；随后接入用户选择的所有者报告并验证失败回退。
### Step 1 — Implement and verify

- Goal: 拆分 Windows 核心和耗时夹具，同时保留现有测试与保守复用。
- Dependencies: 现有 GitHub 托管作业及隔离临时目录。
- Files: .github/workflows/hooks.yml、CONTRIBUTING.md、hooks/smoke-test、hooks/smoke-test-windows.ps1、tools/ci-reuse.py、tools/test-ci-reuse.py、tools/local-ci-evidence.py、tools/test-local-ci-evidence.py。
- Implementation checklist:
  - [x] Implement the approved change.
  - [x] Run focused verification.
- Acceptance: 四个 Windows 作业都成功才允许复用完整 smoke，任何缺失或失败均拒绝；仅回放夹具变化且可信 CI 基线通过时可复用核心分片。本地已运行完整 fixtures 才能同时复用两组夹具。
- Verification: 运行复用单元测试，独立运行 Windows 分片并核对工作流连接。
- Rollback: 恢复单 Windows 作业和现有复用名单。
- Status: done；远端三平台检查通过，本地证明上传端到端验证保留为后续事项。

## Checkpoints

## Verification / Review

- Windows PowerShell 语法检查通过；工作流 YAML 解析和分片接线检查通过。
- 本地运行 `tools/test-ci-reuse.py -v` 的 20 项通过，覆盖分片缺失、失败、跳过、错误提交和不安全路径回退。
- 用户要求避免重复本地全量测试；完整 Windows 分片留给远程 CI，不将本地快速检查视为三平台验证。
- 本地影响命令包含未提交变更和未跟踪文件；未受影响仍须有可信通过基线，不能把普通日志视作 CI 证据。
- 远程和本地使用同一个核心影响判断；目前仅允许两份 Copilot 回放夹具和任务文档，不明路径一律重跑。
- `tools/test-ci-reuse.py` 的 21 项与 `tools/test-local-ci-evidence.py` 的 6 项通过；后者用模拟调用覆盖先跑后发布、错误环境、身份和失败回退，并未实际发布 GitHub 状态。
- 三个分片的本地证据检查与回退接线经 YAML 解析核对；没有声称远端已执行或耗时已实测改善。
- 隔离修复实测：Hook 启动及 Windows 任务生命周期通过；本机标准输入子进程自检超时后，后代进程占用临时文件，未完成核心分片。超时处理改为结束该测试进程树后等待，再清理；完整分片及 CI 耗时仍待复验。
- 标准输入保持打开的核心子进程独立实测通过，耗时 249.8 秒；原 240 秒限制在本机不足，现调整为 600 秒，并避免把超时原因断言为输入卡死。Windows 进程树结束已用独立测试进程验证。
- Windows 三分片本机串行实测：core 通过 580.1 秒；fixtures 在 975.0 秒失败，`test-repository-rule-checks` 在首组规则检查通过后返回非零，原因待定位；remote 通过 512.2 秒。测试使用模拟的本机证据上下文，没有上传 GitHub 状态；不能据此声称整套测试通过或远端 CI 提速。
- 定位 fixtures 失败为临时目录层级过深，Git 创建工作树时报告 `$GIT_DIR too big`；缩短当前工作树内的临时路径后，原失败创建场景及完整仓库规则夹具均通过。完整 fixtures 分片随后通过，耗时 2170.8 秒；使用模拟证据上下文，未上传 GitHub 状态。
- 核心检查改为在保持标准输入打开的子进程中只运行一遍，包含原有 Codex Hook 和环境检查；同机 core 实测通过，580.1 秒降至 338.2 秒（约 42%）。为主要 Windows 夹具循环添加逐项计时；远端 CI 和其他独立夹具耗时尚待观测。
- 基于已批准的 Windows 并行优化，将 fixtures 拆成两个独立 GitHub 作业；默认 fixtures 仍运行全部内容。校验覆盖两组均必需且失败或缺失不复用，作业实际耗时与隔离并行结果仍待 CI 验证。
- 补充所有 Windows 夹具及远程 Todo 子项耗时；所有者状态记录各比较字段的短诊断指纹，CI 未命中时显示差异字段，指纹不参与复用授权。只有实际 CI 运行后才能按测量结果平衡分组和判断命中率。
- PR #182 的 Hooks run 51543115757 在提交 d306911 上通过：Ubuntu 1m56s，macOS 重试后 7m14s，Windows core 2m07s、fixtures-a 6m30s、fixtures-b 10m18s、remote 3m40s；其余检查通过。首次 macOS 未分配运行器，重试后实际执行。未上传所有者证明，不能声称本地到 CI 的真实复用已验证。
## Change Log

## Follow-ups

- 本机报告依赖用户信任所有者账号和机器，无法证明运行环境未被篡改；非所有者和环境不匹配时不复用。
## Version History

- v1 — planning.
