# Plan — 修复从只读咨询转向仓库写入或委派实施时漏登记任务的问
> Task version: v1
> Status: completed

No spec required — small, self-contained task.

## Reference Pointers

## Related Tasks

## Skills / Tools Used

- [PRD] Unaided — considered: defect investigation；读取原会话、分支和共享提醒的实现，核对漏报状态。
- [Plan] Unaided — considered: work breakdown；区分主代理的适用性判断、宿主提醒和实际登记。
- [Test] Unaided — considered: testing strategy；同一仓库按咨询、短答确认两轮回放事件，检查副作用。

## Preconditions

依据 CONTRIBUTING.md 和 CODE_STYLE.md，在独立工作树修改面向所有插件用户的规则和共享命令。仓库索引指向的 README 和 runtime 说明用于核对五种宿主的现有接线。

## Plan Review

- Verdict: sound
- Coverage: 首次使用、已有登记、外部目录及咨询转实施的组合。
- Verifiability: 对照旧实现的空输出和修复后的宿主事件回包，并检查磁盘。
- Layer ownership: Skill 定义适用性，宿主提醒提供上下文，主代理在实施或委派之前登记。

## Approval

- Status: approved
- Approved by: 用户
- Approved at: 2026-12-01 10:54 +0800
- Approved version: v1
- Approved scope: PRD / Plan

## Steps

### Step 1 — 补齐首次登记提醒与回归

- Goal: 让短答确认后的第一次实施或写入委派进入 TaskFlow。
- Dependencies: Git 检出、共享 UserPromptSubmit hook、原有本地或远端 Todo 后端。
- Files: hooks/prompt-reminder、hooks/smoke-test、Skill 和宿主说明。
- Implementation checklist:
  - [x] 更新首次使用时的适用性规则和共享提醒。
  - [x] 运行咨询转实施回归并核对各宿主接线。
- Acceptance: 按 PRD 的可观察行为验收。
- Verification: 在临时仓库调用真实 hook，运行相关既有测试、技能验证和 git diff --check。
- Rollback: 回退共享提醒和对应规则、测试。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-01 Step 1: 真实 hook 和 Windows 启动命令回放通过，验证已记入 Plan

- 修复前在空 Git 检出回放咨询及后续“同意”，两轮均无输出。修复后在新检出和仓库外路径回放两轮，均返回基于实际行动判断的条件提示，磁盘上未出现 TaskFlowDocs。
- Windows Codex commandWindows 启动器在含中文和空格的路径上返回正确事件。既有逐轮提醒、远端后端与无效配置、工作树发现和宿主接线夹具通过，五份宿主配置均指向同一提醒。离线 evals 六项、技能格式和 git diff --check 通过。
- 上述测试验证命令、事件与输出。真实宿主中模型收到提示后是否按顺序登记，仍需实际会话验证。

- GitHub Hooks 在 c1c85eb 通过 Ubuntu、macOS、Windows 完整 smoke、evals、CI 复用和 Todo 合并审计。发布检查按路径跳过。

## Change Log

- 2026-12-01 用户明确按工作是否适用决定登记，包括跨目录选定目标项目；首次文件编辑采用提醒，写入委派前登记，只读委派继续。

## PR 模板对应项

- 目标和范围见 Step 1；目标仓库为 hkwuks/TaskFlow，基线 main 包括 PR #152。
- 本地验证见 Verification / Review；真实宿主遵循情况作为后续验证。

## Follow-ups

## Version History

- v1 — planning.
