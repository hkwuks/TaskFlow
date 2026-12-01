# 修复工作树写入入口
> Task version: v2
> Status: completed

## Related Tasks

承接已归档的 2026-12-01-worktree-ownership v1，修复已复现的两种入口遗漏。

## Skills / Tools Used

- [PRD] Unaided — considered: defect investigation；对照实际复现和入口源码确认边界。
- [Plan] Unaided — considered: work breakdown；分开处理领取与首次核实，最后验证共用入口。
- [Test] Unaided — considered: testing strategy；临时仓库模拟两个会话、不同远端基线和离线续写。

## Preconditions

依据仓库贡献指南、代码风格和文档索引，修改所有安装用户可用的 hooks 与 Skill。分支 fix/2026-12-01-write-entry，基线 58f89b3。

## Plan Review

- Verdict: sound
- Coverage: 写命令、宿主写事件、本地与远程规划、重复进入和只读入口。
- Verifiability: 检查会话集合、返回值、远程调用次数及磁盘文档是否生成。
- Layer ownership: 共享入口维护工作树本地事实，宿主传递事件身份，显式命令负责访问远端。

## Approval

- Status: approved
- Approved by: 用户
- Approved at: 2026-12-01 14:02 +0800
- Approved version: v2
- Approved scope: PRD / Plan

## Steps

### Step 1 — 接入写入前检查与回归测试

- Goal: 恢复会话占用并验证首次规划使用的分支起点。
- Dependencies: 现有交接锁、领取记录和分支基线核实命令。
- Files: hooks、Skill 和宿主说明。
- Implementation checklist:
  - [x] 实现并验证写入前登记和基线凭据。
- Acceptance: 按 PRD 验收。
- Verification: 真实 Git 仓库测试、事件回放、既有回归及差异检查。
- Rollback: 回退独立修复提交。
- Status: done

### Step 2 — 确认提议并进入正确工作树

- Goal: 复用原任务及条件，统一续做与新建入口，核实宿主写入行为。
- Implementation checklist:
  - [x] 验证任务标识与阶段、归档工作树复用、缺少首次提交和 Desktop 写入。
- Acceptance: 三个真实会话的失败路径有可重复的检查。
- Status: done

## Verification / Review

- 2026-12-01 Step 2: 任务续做、工作树自动选择和定向回归通过；当前 Desktop 嵌套补丁硬拦截实测未通过，已记录。

- 2026-12-01 Step 1: 通过写入登记、外部基线与离线续写回归

- 临时 Git 仓库验证：释放后 intake、宿主 Edit 与 apply_patch 恢复各自会话的占用，只读查询不领取，锁竞争时拒绝写入。
- 非 main 远端基线落后、开发分支未包含基线时，本地和远程 Todo 的首次规划都在创建文档前停止。合入最新基线后规划成功，已有开发提交保留；既有任务和已核实的工作树可离线继续。
- 通过写入口、工作树占用与复用、账本锁、基线文档许可、远程 Todo 提升/状态/归档回归，以及首次文档隔离和跨工作树能力记录的定向 smoke。
- 本机使用 Windows 和 Git Bash，完整跨平台 CI 待运行。

- v2 验证通过：复用现有 Todo、版本过期停下、多个工作树存在同一记录时报告歧义、阻断阶段不领取，以及空仓在首次提交前停止。读取建议不改变占用。普通开始入口自动复用了已归档的工作树，保留原 gitdir、旧分支与交接记录。针对提示、交接恢复及并发占用的 Git Bash 回归通过。
- Desktop 实测（安装版 1.2.9+codex.20261127）：在临时仓库主检出的 fix 分支调用 promote 得到 exit 3，随后在主检出和关联工作树分别通过 functions.exec 调用 tools.apply_patch。读取两处 probe.txt 均为新内容，均有 git diff。主检出硬拦截验收未通过，宿主向插件派发的内层事件未知，临时仓库已清理。

## PR 验证

- [PR #155](https://github.com/hkwuks/TaskFlow/pull/155) 采用仓库的 `.github/pull_request_template.md`。Summary 和 Scope 对应工作树登记、提议续做和基线检查；Task 对应 TF-20261201-d77eb7；Base 与 Target 对应已核实的 hkwuks/TaskFlow main（58f89b3）。
- Verification 对应 Git 差异检查、Skill quick_validate、定向回归与 GitHub Hooks。Review boundaries 对应已核对的文件清单、敏感信息与上面的 Desktop 实测限制。
- 首轮 Ubuntu smoke 发现提示增加一行，提交 f834403 保留原有四行输出。未更改测试断言。
- 第二轮 Ubuntu smoke 报告两次领取成功后丢失一个会话。WSL Ubuntu 的 uutils mkdir 0.10.0 可重现两个进程同时成功创建同一路径。提交 423b7d5 先用 Bash noclobber 独占创建临时占位文件，再创建目录锁。修复后，同一环境 150 轮双会话竞争均保留两名持有者，原并发和非阻塞锁用例通过。

- 代码提交 423b7d5 的 [Hooks 工作流](https://github.com/hkwuks/TaskFlow/actions/runs/46594355284) 通过。Ubuntu、macOS、Windows、evals 和三项前置检查全部成功，release 按条件跳过。Skill quick_validate 和 `git diff --check origin/main...HEAD` 通过。
- PR 标题与正文使用英文；Desktop 安装候选版后的主检出硬拦截仍待实机验收。

## Follow-ups

- 在安装候选版本的新 Desktop 会话重复同一对照，核实宿主事件派发，再判定能否由插件强制拦截嵌套补丁。
