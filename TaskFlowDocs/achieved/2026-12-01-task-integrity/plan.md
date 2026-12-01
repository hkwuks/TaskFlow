# 任务目录完整性修复

> Task version: v1
> Status: completed

## Skills / Tools Used

- [PRD] Declared `code-review-and-quality` — defect investigation，已用临时 Git 仓库复现四种异常。
- [Plan] Unaided — considered: work breakdown，将撤销和只读检查分别验收。
- [Test] Unaided — considered: testing strategy，用真实命令和临时目录检验返回码及文件内容。

## Plan Review

- Verdict: sound
- Coverage: 包含旧任务、空模板、用户草稿、错误布局和未跟踪文件。
- Verifiability: 对照回归用例的退出码、诊断路径和保留下来的文件。
- Layer ownership: 插件 hooks 负责判定；测试进入 smoke-test。改动影响所有安装者。

## Approval

- Status: approved
- Approved by: 用户
- Approved at: 2026-12-01 10:13 +0800
- Approved version: v1
- Approved scope: PRD / Plan

## Steps

### Step 1 — 修复撤销和仓库诊断

- Goal: 提升时记录原始文档，撤销前验证；检查目录、Todo 引用和未跟踪文件。
- Dependencies: Git、Bash、已有的本地测试夹具。
- Files: hooks/task、hooks/repository-check、hooks/smoke-test、技能说明。
- Implementation checklist:
  - [x] 实现文件保护与只读检查。
  - [x] 验证四项回归和正常路径。
- Acceptance: 见 PRD。退出前报告具体文件或缺失路径。
- Verification: 使用 Git Bash 执行针对性测试，运行技能格式检查和 Git 空白检查。
- Rollback: 回退本次实现；保留任务原件和 Todo。
- Status: done

## Verification / Review

- 2026-12-01 Step 1: 新增回归与相关既有 smoke 用例通过

修复前四种异常均已复现。修复后 Windows Git Bash 运行 hooks/test-task-integrity 通过，覆盖大小任务、变更与缺失的 Spec、隐藏研究资料、无初始摘要、Todo 不完整、根目录文档与围栏示例、失效引用和未跟踪文件。原 smoke-test 的撤销、未提交文档和孤立目录三段用例通过。技能 quick_validate.py 与 git diff --check 通过。GitHub Hooks 首轮发现两份 hooks 目录清单漏列新增回归脚本。补齐清单并单独验证清单断言后，提交 4edf8c5 的 Ubuntu、macOS、Windows 完整 smoke、evals、CI 复用测试和 Todo 合并审计全部通过。release 作业按变更路径跳过。

## Change Log

- 2026-12-01 用户同意三项处置原则，并确认原工作树空闲。

## Follow-ups

独立待办 TF-20261201-643914。工作树空闲机制建议由占用方在最后一次写入结束后显式释放。交接记录存放于工作树专属 Git 元数据，绑定工作树身份、分支、HEAD 和占用会话。接手时在同一把锁下核对并消费释放记录，重新运行现有交接检查。多个会话中任一仍占用、记录失配或会话异常消失时保留未知状态。仅在必须复用状态未知的树时询问用户。当前版本仍使用人工确认。

## PR 模板对应项

- Summary 和 Scope 对应本计划的 Step 1；变更影响插件命令和随包说明。
- TaskFlow traceability 使用本任务路径，目标为 hkwuks/TaskFlow 的 main。
- Verification 对应本地验证记录，Hooks 矩阵结果由草稿 PR 跟踪。
- Review boundaries 对应本任务范围、测试使用的临时夹具，以及独立的工作树机制待办。

## Version History

- v1 — 初版。
