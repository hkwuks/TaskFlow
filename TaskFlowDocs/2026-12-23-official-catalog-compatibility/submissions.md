# 收录材料与待办

本文件记录公开投稿材料与状态；提交不代表已收录。需要固定版本的正式投稿必须指向包含本任务改动的发布标签及其实际提交，不使用旧版 `v1.3.12` 冒充。

## Gemini CLI

- 仓库：https://github.com/hkwuks/TaskFlow
- 扩展名：`taskflow`；描述：`TaskFlow workflow for coding agents`。
- Release 附件：`win32.taskflow.tar.gz`、`linux.taskflow.tar.gz`、`darwin.taskflow.tar.gz`；归档根目录包含扩展清单。
- 公开仓库需添加 `gemini-cli-extension` topic。官方说明画廊依赖 GitHub 代码搜索，单靠 Release 附件能否发现尚未证明；根清单和 Git 安装回退必须先处理，不能仅凭附件认定已收录。
- 来源：https://geminicli.com/docs/extensions/releasing/

## GitHub Copilot CLI

- 目录：`github/awesome-copilot` 外部插件 Issue 流程，不直接修改目录数据。
- 名称：`taskflow`；仓库：`hkwuks/TaskFlow`；许可证：`AGPL-3.0-only`；作者：`TaskFlow`；关键词：`workflow`, `skills`, `tasks`, `hooks`。
- 描述：`TaskFlow provides a traceable requirements, planning, verification, and archive workflow for repository tasks.`
- 提交时填写包含本任务的发布标签、标签实际解析到的 40 位提交、版本号和插件根目录；审核后按官方流程更新。
- 来源：https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md

## Claude Code

- 用户已取消 Claude 官方目录收录申请；保留现有 Claude Code 插件兼容、安装方式和验证，不提交该目录。
- 提交入口：https://claude.ai/directory/manage 。使用 `.claude-plugin/plugin.json`、根 README 和 Hook，提交前复核目录要求与身份权限。
- Claude Code 2.1.311 的 `plugin validate .claude-plugin/plugin.json --profile directory --json` 通过，提示缺少图标但标为非阻断；是否需要正式展示图标由提交界面和审核决定。
- 来源：https://github.com/anthropics/claude-plugins-official

## CodeBuddy 与 WorkBuddy

- CodeBuddy 官方目录：https://cnb.cool/codebuddy/marketplace ，要求插件清单、README、安全审查，通过 PR 提交。
- WorkBuddy Enterprise 文档展示相同 `codebuddy-plugins-official` 目录，并接受 `.codebuddy-plugin/plugin.json`；实际客户端安装及 Hook 仍待验收。
- 来源：https://cloud.tencent.com/document/product/1831/137031 和 https://cloud.tencent.com/document/product/1831/137036

## dsh 社区目录

- 社区目录：https://github.com/awesome-dsh-plugin/awesome-dsh-plugin ，不是 DeepSeek 官方市场。
- 仓库 `package.json` 已声明 `dsh.bundle`；按投稿规则使用独立 YAML，当前发布版本及可安装行为已在投稿正文中说明验证范围。
- 已提交社区目录 PR：https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/25837 。当前等待对方检查和审核，尚未收录；提交正文说明了已验证的 npm 打包安装及未验证的真实任务事件。
- 来源：https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/blob/main/contributing.md
