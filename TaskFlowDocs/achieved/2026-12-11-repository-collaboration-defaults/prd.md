# 补齐 PR 与 Issue 模板和 CI 的仓库预检
> Task version: v1
> Status: completed

## Goal

让 TaskFlow 在目标仓库开工时告诉 Agent 现有 PR/MR 模板、Issue 模板和 CI 配置在哪、缺哪项。发生对应操作时，Agent 读取仓库规则并填好可用内容。仓库缺项时，可以在授权后安装符合本仓库实情的成果。

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- #168 修复开工和批准时漏读贡献规范的问题，当前 `repo-rules` 识别 `CONTRIBUTING.md` 与 `CODE_STYLE.md`。
- TaskFlow 的 `main` 已有 `.github/pull_request_template.md` 和 `.github/workflows/hooks.yml`，还缺 Issue 模板。保留现有 Hooks 工作流作为本仓库验证入口。
- 用户确认覆盖 GitHub 和 GitLab，其他托管平台允许显式提供仓库内文件。开工列出缺项，按具体任务用途核对。模板可安装，CI 使用可核实的仓库命令。
- 用户补充要求 AI 填出实质内容，不能只交标题。对仓库模板要写清需要填什么、用什么证据。对要发布的 PR/MR 或 Issue 正文要用本次变更或复现的实际事实填好。

## Requirements

1. 从目标 Git 仓库发现托管平台与原生文件位置。发现已有文件时提示读取。无仓库文件时如实报告未知或缺项。
2. 仅在提 PR/MR、建 Issue 或任务涉及 CI 的对应流程核对该项。适用时可采用明确的替代文件，或说明暂缓原因及后续处理。
3. 提供 PR/MR 和 Issue 可阅读的默认模板。生成仓库模板及填实际正文时，AI 先读项目规范、已有脚本和变更、复现或目标记录，再据实写内容或说明待核实项。不得把说明性注释、空表头和占位符当成完成。
4. 有适用的运行命令、执行环境与依赖依据才起草 CI。配置要能运行项目实际的构建、检查或测试。证据不足时保留缺口及适用的本地验证，避免添加永远成功的占位工作流。
5. TaskFlow 仓库新增可用的 GitHub Issue 模板，现有 PR 模板和 Hooks 工作流继续承担现有职责。

## Acceptance Criteria

- A1. GitHub 和 GitLab 夹具各在实际仓库位置识别三类文件。缺项、混合远端、自托管或其他平台在输出中有可操作的提示。只读预检前后 Git 与文件状态一致。共享仓库子项目报告 Git 根的托管文件。
- A2. 执行相关阶段时给 Agent 对应文件和下一步。普通开发的 Plan 不因无关的 PR、Issue 或 CI 缺项被拦下。适用项的替代路径和暂缓理由可定位，历史任务和原有两项规则保持既有处理。
- A3. 默认模板指导 AI 写清改了什么、为什么与怎么验证，或问题的环境、复现及预期，或功能的目标与验收。标题、注释、占位或空勾选清单组成的实质空正文被拒；包含可定位事实的实际正文通过语法和完整性检查。已有自定义模板保留，由 Agent 核对其专有要求。
- A4. CI 夹具用已存在的真实检查命令通过一次，并在命令失败时报告失败。无命令依据时输出待核实内容。项目已有 CI 时提示如何读取并复用，不自动重写。
- A5. TaskFlow 的两类 Issue 模板内容可从仓库验证，现有 Hooks 流水线定义可比对，五个宿主入口都有具名验证记录。

## External Facts

- Depends on external facts: yes
- Source: https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates
- What it settled: GitHub PR 与 Issue 有不同的有效路径和文件格式，Issue 表单与选择器配置需要分开识别。
- Source: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- What it settled: GitHub 的 CI 使用仓库根工作流目录的 YAML，是否执行检查取决于事件及任务。
- Source: https://docs.gitlab.com/user/project/description_templates/
- What it settled: GitLab 的 Issue 和 MR 模板目录不同，群组及项目也可能提供模板。
- Source: https://docs.gitlab.com/ci/pipelines/settings/
- What it settled: GitLab CI 有常规根路径及自定义配置路径。

- GitHub 支持仓库原生 PR 模板、Markdown Issue 模板和 Issue 表单。工作流 YAML 位于仓库根的 `.github/workflows`。见 `reference/hosting.md`。
- GitLab 在 Git 根的 `.gitlab/merge_request_templates`、`.gitlab/issue_templates` 读取模板。CI 常用根级 `.gitlab-ci.yml`，项目设置可另指定。见 `reference/hosting.md`。

## In Scope

- 共享 repo-rules 开工和阶段核对入口、各宿主共用的 Agent 工作流说明、默认模板、TaskFlow 自身的 Issue 模板与聚焦验证。

## Out of Scope

- 不更改远端设置、外部继承模板、分支保护和发布工作流。对无法由本地证明的外部配置，允许凭项目记录显式说明。本文档批准只授权本仓库这项实施。

## Risks / Deferred Items

- 避免误把空目录、GitHub Issue 选择器配置或已有的仅发布 CI 当作足够的验证。多个本地模板要让 Agent 选择最匹配的一个，并读完其专有字段。

## Open Questions

- 三项政策及 AI 填充要求已确认。具体实现以本版 Spec 与 Plan 批准为准。
