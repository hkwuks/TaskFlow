# Plan — 插件升级后保持 Todo 合并驱动可用

> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md#Interfaces, Data Flow, and Contracts`。

## Reference Pointers

- `prd.md#Background / Confirmed Facts` 有已经复现的现场。

## Related Tasks

- TF-20261213-5e2dee。

## Skills / Tools Used

- [PRD] Declared `agent-skills:debugging-and-error-recovery` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 当前仓库已启用 v1.3.7，Git 的 merge.taskflow-todo.driver 仍引用已删除的 v1.3.0 安装脚本。前次处理 #171 时从 Git 收到找不到合并脚本的错误。隔离夹具也复现了 config.lock 阻塞更新时安装器静默退出。
- [Spec] Declared `agent-skills:api-and-interface-design` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 在 Git 的共用元数据下保存归本 clone 所有的驱动副本。临时文件和目标同目录，成功备好副本后才更新 Git 配置。Git 调用时取得当前 checkout 的 common dir。现有驱动声明迁移失败时保留原配置并仅对已失效的配置提示；会话返回既有有效 JSON 提示，保留其他启动信息。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 按失败复现、共用逻辑、宿主入口的顺序安排可以单独验证的步骤。
- [Test] Declared `agent-skills:test-driven-development` — purpose: 形成该阶段交付；outcome: succeeded；incorporated: 真实 Git 合并保留两侧待办；删除旧缓存仍可运行。旧路径加配置锁能产生修复提示，解锁后启动自动恢复。

## Capability Contributions

- [PRD] `agent-skills:debugging-and-error-recovery` | prd.md#Requirements | 当前仓库已启用 v1.3.7，Git 的 merge.taskflow-todo.driver 仍引用已删除的 v1.3.0 安装脚本。前次处理 #171 时从 Git 收到找不到合并脚本的错误。隔离夹具也复现了 config.lock 阻塞更新时安装器静默退出。
- [Spec] `agent-skills:api-and-interface-design` | spec.md#Interfaces, Data Flow, and Contracts | 在 Git 的共用元数据下保存归本 clone 所有的驱动副本。临时文件和目标同目录，成功备好副本后才更新 Git 配置。Git 调用时取得当前 checkout 的 common dir。现有驱动声明迁移失败时保留原配置并仅对已失效的配置提示；会话返回既有有效 JSON 提示，保留其他启动信息。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 锁定当前故障 | 按失败复现、共用逻辑、宿主入口的顺序安排可以单独验证的步骤。
- [Test] `agent-skills:test-driven-development` | plan.md#Step 3 — 核对五宿主入口与既有行为 | 真实 Git 合并保留两侧待办；删除旧缓存仍可运行。旧路径加配置锁能产生修复提示，解锁后启动自动恢复。

## Preconditions

- 核对远端 `main@a2b0afe` 后已建立独立工作树。阅读 `CONTRIBUTING.md`、`CODE_STYLE.md`，将变更放入共享插件流程。
- 实现等待 v1 批准。用户已确定失败时的处理方式。

## Plan Review

- Verdict: sound
- Coverage: 真实 Git 合并保留两侧待办；删除旧缓存仍可运行。旧路径加配置锁能产生修复提示，解锁后启动自动恢复。
- Verifiability: 保留修复前失败、修复后通过及反例。
- Layer ownership: 在 Git 的共用元数据下保存归本 clone 所有的驱动副本。临时文件和目标同目录，成功备好副本后才更新 Git 配置。Git 调用时取得当前 checkout 的 common dir。现有驱动声明迁移失败时保留原配置并仅对已失效的配置提示；会话返回既有有效 JSON 提示，保留其他启动信息。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-13 00:43 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: b11caf21e249cde02c89a79507fc8dc2c02b399e

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 3 | 验证Claude Code 的 SessionStart 事件和共享安装器。
- host-coverage/codex: Step 3 | 验证Codex Windows 启动器、SessionStart 回放和真实 Git。
- host-coverage/codebuddy: Step 3 | 验证CodeBuddy 的 SessionStart 配置及共享安装器。
- host-coverage/dsh: Step 3 | 验证dsh 的 SessionStart 适配和共享安装器。
- host-coverage/trae: Step 3 | 验证Trae 的 SessionStart 配置及共享安装器。

## Steps

### Step 1 — 锁定当前故障

- Goal: 锁定当前故障。
- Dependencies: 已批准的 v1。
- Files: `hooks/smoke-test`。
- Implementation checklist:
  - [x] 在安装器测试段复现缓存被删和 Git 配置锁导致的静默失效。
- Acceptance: 复现或修复结果可通过相同入口核实。
- Verification: 保存命令、检查位置和实际退出状态。
- Rollback: 各步骤只涉及本任务代码和测试。
- Status: done

### Step 2 — 实现并验证最小修复

- Goal: 实现并验证最小修复。
- Dependencies: Step 1。
- Files: `hooks/install-git-hygiene`、`hooks/session-start`。
- Implementation checklist:
  - [x] 运行真实 Git 创建两条分支，分别编辑待办；使用 common dir 合并，重复运行安装器和测试升级刷新。
- Acceptance: 复现或修复结果可通过相同入口核实。
- Verification: 保存命令、检查位置和实际退出状态。
- Rollback: 各步骤只涉及本任务代码和测试。
- Status: done

### Step 3 — 核对五宿主入口与既有行为

- Goal: 核对五宿主入口与既有行为。
- Dependencies: Step 2。
- Files: 两个共享 Hook、回归及运行文档。
- Implementation checklist:
  - [x] 回放五宿主的 SessionStart 接线、共享命令和会话提示；在当前 clone 验证配置和副本读回。
- Acceptance: 真实 Git 合并保留两侧待办；删除旧缓存仍可运行。旧路径加配置锁能产生修复提示，解锁后启动自动恢复。
- Verification: 保存命令、检查位置和实际退出状态。
- Rollback: 各步骤只涉及本任务代码和测试。
- Status: done

## Checkpoints

- v1 完成后提交可验证的完整仓库检查点。

## Verification / Review

- 2026-12-13 Step 3: 完成五宿主入口核对，并在当前 clone 写入已验证的 Git 本地修复。

- 2026-12-13 Step 2: 当前工作树通过稳定驱动迁移、刷新和实际 Git 合并回归。

- 2026-12-13 Step 1: 旧配置锁下无提示的失败已经重现。

- Windows 启动器调用 test-project-scope。修前配置锁下缺少提醒，修后开工照常并返回提示，锁解除后旧路径迁到 Git common dir，模拟旧副本能自动刷新。
- Windows Git Bash 运行既有 Todo 合并与安装器回归段，普通并行合并和真实冲突均通过。单独用链接工作树验证现场安装缓存被删后仍合入两侧条目。
- test-host-parity 通过。已读回当前 TaskFlow clone 的 .git/config 和 TaskFlow 的驱动副本，仓库原有修改的 SHA-256 不变。
- host-coverage/claude-code: verified | reference/host-validation.md
- host-coverage/codex: verified | reference/host-validation.md
- host-coverage/codebuddy: verified | reference/host-validation.md
- host-coverage/dsh: verified | reference/host-validation.md
- host-coverage/trae: verified | reference/host-validation.md

## Pull Request

- Summary 与 Scope 对应升级后持续可用的 Todo 合并驱动。TaskFlow traceability 记录 TF-20261213-5e2dee、本任务文件、目标 hkwuks/TaskFlow 和 main 基线 a2b0afe。
- Verification 对应本计划的本地结果、`git diff --check`、Skill 校验及即将运行的 GitHub Hooks。
- Review boundaries 对应本任务数据、验证边界及已核对的文件范围。用户确认将四个独立工作树的已验证修复一起提 PR，在通过 CI 后归档并合并。
- [PR #173 的 Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/49001772407) 在合并四项修复的代码提交 72f2305 上通过，包括 Ubuntu、macOS、Windows 冒烟、发布校验、场景评估及 Todo 合并审计。

## Change Log

- v1 按已确认的失败处理定义修复和回归。

## Follow-ups

- 五宿主证据按实际验证方式记录。

## Version History

- v1 — planning.
