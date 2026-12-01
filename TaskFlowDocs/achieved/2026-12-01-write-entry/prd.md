# 写入时登记会话与规划前核实基线
> Task version: v2
> Status: completed

## Goal

防止释放工作树后继续写入却显示空闲，并在外部工具建立的开发分支上阻止基于过期提交生成首份规划文档。

## Task Kind

- Kind: defect

## Requirements

写命令及宿主可观察的文件写入先领取当前会话，只读入口不领取。首次规划验证所选本地基线等于远端，并且该提交是开发分支祖先。TaskFlow 建树时已核实的起点可沿用，已有任务后续更新无需重新联网。

## Acceptance Criteria

释放后 intake、promote、直接写文件能恢复占用并保留其他会话。无身份或交接未结束时拒绝写入。外部工作树落后或历史不相交时，首次本地、远程规划都不产生任务文档；允许基线之后已有开发提交。已有任务可离线继续。

## 续做与工作位置

提议保留项目、任务或 Todo、动作与前置条件，仅留在对话。确认最近一条明确提议后，核对当前记录、阶段和工作树；上下文不完整时依据可核实记录恢复，并列未选或仍有歧义才询问。先复用符合条件的工作树，无首次提交时先确认基线范围。用真实 Desktop 的文件结果检验宿主边界。

## External Facts

- Depends on external facts: no
- Why not: 原因和验收均可由仓库内 `hooks/task`、`hooks/base-write-gate` 以及临时 Git 远端重现。
