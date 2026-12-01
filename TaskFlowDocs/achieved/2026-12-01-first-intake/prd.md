# 首次实施前登记任务

> Task version: v1
> Status: completed

## Task Kind

- Kind: defect

## 已确认事实

在一段 ETF 实验会话中，前两轮是咨询。用户同意方案后，主代理委派写代码和取数，并在旧分支上新增报告，用户提醒后才登记任务。该检出没有 TaskFlowDocs，逐轮提醒对这种状态直接退出。

## 验收条件

- 按工作是否需要 TaskFlow 判断，包括首次使用的检出和从仓库外选定目标项目的会话。从咨询转为写项目脚本、保存实验产物或委派实施时，提醒主代理在首次实施动作前登记。
- 咨询和只读调查不创建任务。短答结合前一轮方案处理，不用关键字推断用户意图。
- 验证提醒的宿主事件、记录与未记录仓库、仓库外路径、无效路径、只读行为、发布及非开发文档例外。

## External Facts

- Depends on external facts: no
- Why not: 入口状态由 `hooks/summarize-state` 生成，`hooks/prompt-reminder` 消费，其宿主事件已有本地配置与测试。
