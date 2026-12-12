# Plan — 版本回退点检查不漏掉子模块改动

> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md#Interfaces, Data Flow, and Contracts`。

## Reference Pointers

- `prd.md#Background / Confirmed Facts` 有已经复现的现场。

## Related Tasks

- TF-20261112-f593c5。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 真实夹具中子模块变脏，通常的 Git status 无输出，显式 --ignore-submodules=none 能查到，而 version-baseline check 返回 0。任务项目在仓库子目录时，版本回退点的检查范围仍是整个 Git 仓库。
- [Spec] Declared `agent-skills:api-and-interface-design` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 保持 CLI 参数、基线存储位置、祖先验证和任务文件排除规则。执行仓库状态读取时显式使用 --ignore-submodules=none，覆盖 Git 自带的子模块忽略配置，同时保留子模块自身对已忽略文件的正常判断。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 按失败复现、共用逻辑、宿主入口的顺序安排可以单独验证的步骤。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 同一夹具能区分干净、已改跟踪文件、未跟踪文件、子模块提交但主仓未提交引用和整条 Git 记录已提交五种场景。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 真实夹具中子模块变脏，通常的 Git status 无输出，显式 --ignore-submodules=none 能查到，而 version-baseline check 返回 0。任务项目在仓库子目录时，版本回退点的检查范围仍是整个 Git 仓库。
- [Spec] `agent-skills:api-and-interface-design` | spec.md#Interfaces, Data Flow, and Contracts | 保持 CLI 参数、基线存储位置、祖先验证和任务文件排除规则。执行仓库状态读取时显式使用 --ignore-submodules=none，覆盖 Git 自带的子模块忽略配置，同时保留子模块自身对已忽略文件的正常判断。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 锁定当前故障 | 按失败复现、共用逻辑、宿主入口的顺序安排可以单独验证的步骤。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — 核对五宿主入口与既有行为 | 同一夹具能区分干净、已改跟踪文件、未跟踪文件、子模块提交但主仓未提交引用和整条 Git 记录已提交五种场景。

## Preconditions

- 核对远端 `main@a2b0afe` 后已建立独立工作树。阅读 `CONTRIBUTING.md`、`CODE_STYLE.md`，将变更放入共享插件流程。
- 实现等待 v1 批准。用户已确定失败时的处理方式。

## Plan Review

- Verdict: sound
- Coverage: 同一夹具能区分干净、已改跟踪文件、未跟踪文件、子模块提交但主仓未提交引用和整条 Git 记录已提交五种场景。
- Verifiability: 保留修复前失败、修复后通过及反例。
- Layer ownership: 保持 CLI 参数、基线存储位置、祖先验证和任务文件排除规则。执行仓库状态读取时显式使用 --ignore-submodules=none，覆盖 Git 自带的子模块忽略配置，同时保留子模块自身对已忽略文件的正常判断。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-13 00:43 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: b91e53980a61db85ca70c0902358545c31c78174

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 验证Claude Code 的共享 Git checkpoint CLI。
- host-coverage/codex: Step 3 | 验证Codex Windows 启动器调用 Git checkpoint 测试。
- host-coverage/codebuddy: Step 3 | 验证CodeBuddy 的共享 checkpoint CLI。
- host-coverage/dsh: Step 3 | 验证dsh 的共享 checkpoint CLI。
- host-coverage/trae: Step 3 | 验证Trae 的共享 checkpoint CLI。

## Steps

### Step 1 — 锁定当前故障

- Goal: 锁定当前故障。
- Dependencies: 已批准的 v1。
- Files: `hooks/test-version-baseline`。
- Implementation checklist:
  - [x] 在已有 checkpoint 用例中通过本地子仓构造三种脏状态，先记录旧实现放行。
- Acceptance: 复现或修复结果可通过相同入口核实。
- Verification: 保存命令、检查位置和实际退出状态。
- Rollback: 各步骤只涉及本任务代码和测试。
- Status: done

### Step 2 — 实现并验证最小修复

- Goal: 实现并验证最小修复。
- Dependencies: Step 1。
- Files: `hooks/version-baseline`。
- Implementation checklist:
  - [x] 加入仓库级状态读取开关，验证子模块最终提交及主仓引用都记录后放行。
- Acceptance: 复现或修复结果可通过相同入口核实。
- Verification: 保存命令、检查位置和实际退出状态。
- Rollback: 各步骤只涉及本任务代码和测试。
- Status: done

### Step 3 — 核对五宿主入口与既有行为

- Goal: 核对五宿主入口与既有行为。
- Dependencies: Step 2。
- Files: 现有 checkpoint、project workspace 夹具和相关文档。
- Implementation checklist:
  - [x] 用 Git for Windows 和 Bash 的既有入口复验，并核对声明子项目从其目录运行的边界。
- Acceptance: 同一夹具能区分干净、已改跟踪文件、未跟踪文件、子模块提交但主仓未提交引用和整条 Git 记录已提交五种场景。
- Verification: 保存命令、检查位置和实际退出状态。
- Rollback: 各步骤只涉及本任务代码和测试。
- Status: done

## Checkpoints

- v1 完成后提交可验证的完整仓库检查点。

## Verification / Review

- 2026-12-13 Step 3: 通过原生 Windows 启动器的完整回退点夹具，并核对五宿主共用接口。

- 2026-12-13 Step 2: 现有 checkpoint 自动检查已初始化子模块，主仓记录后正常通过。

- 2026-12-13 Step 1: 确认原始 ignore=all 误判，并独立复现嵌套子模块由顶层状态隐藏。

- 旧实现在 Git 配置 ignore=all 时允许既有回退点检查通过；原本加一个顶层 --ignore-submodules=none 仍会漏过嵌套。用三层仓库记录了这两种失败。
- Windows 原生 run-hook.cmd test-version-baseline 通过。跟踪修改、暂存子模块修改、未跟踪文件、子模块独立提交和主仓只暂存引用均拒绝；主仓提交新引用后通过。
- 从声明子项目目录执行可发现项目外的子模块。底层 ignore=all 的嵌套文件仍被检查。既有版本继承、归档、工作树隔离及隐藏索引回归通过。
- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

## Pull Request

- Summary 与 Scope 对应嵌套子模块版本回退点检查。TaskFlow traceability 记录 TF-20261112-f593c5、本任务文件、目标 hkwuks/TaskFlow 和 main 基线 a2b0afe。
- Verification 对应本计划的本地结果、`git diff --check`、Skill 校验及即将运行的 GitHub Hooks。
- Review boundaries 对应本任务数据、验证边界及已核对的文件范围。用户确认将四个独立工作树的已验证修复一起提 PR，在通过 CI 后归档并合并。
- [PR #173 的 Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/49001772407) 在合并四项修复的代码提交 72f2305 上通过，包括 Ubuntu、macOS、Windows 冒烟、发布校验、场景评估及 Todo 合并审计。

## Change Log

- v1 按已确认的失败处理定义修复和回归。

## Follow-ups

- 五宿主证据按实际验证方式记录。

## Version History

- v1 — planning.
