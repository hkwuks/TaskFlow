# Prepare official plugin catalog compatibility and clarify installation for all s
> Task version: v1
> Status: in_progress

## Goal

Prepare official plugin catalog compatibility and clarify installation for all supported hosts

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- v1.3.12 的中英文 README 混排 Gemini 和 Copilot 安装命令；Gemini 目前先构建独立扩展包，Copilot 使用 TaskFlow 自有目录。两者仅有事件夹具验证，不能宣称真人宿主验收已完成。
- Gemini 官方目录要求公开仓库、`gemini-cli-extension` 主题和仓库或发布包根目录的扩展清单；现有构建脚本会按操作系统选择 Hook。
- Copilot 官方目录接受第三方公开 GitHub 项目，但要经过 Issue 自动校验和人工审核，发布引用需要固定到可核实的版本。
- OpenAI 公共目录不接受带生命周期 Hook 的提交包；现有 Codex 插件带 Hook，能否提供单独的受限版本待用户决定。

## Requirements

- 用户后续决定不向 Claude 官方目录投稿；仍须维持并验证 Claude Code 现有兼容与安装。
- 区分七个宿主的安装方式、官方目录与自建目录，核对中英文说明并披露真实验证状态。
- 为公开收录可行的宿主准备兼容和验证方案，不改变既有宿主的行为或版本固定机制。
- 明确官方目录不能提供完整功能时的差异，不静默移除 Hook。

## Acceptance Criteria

- 每个宿主的安装说明与实际打包一致；Gemini 和 Copilot 命令独立且可识别具体版本。
- Gemini 目录兼容方案能验证 Windows、macOS 和 Linux 的 Hook 选择，且不破坏其他宿主。
- 官方目录逐项写明提交条件、需要人工操作或未知事项，不冒充已收录。
- 记录实际执行的宿主验证范围与结果。

## External Facts

- Depends on external facts: yes
- Sources: https://geminicli.com/docs/extensions/releasing/ ; https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md ; https://developers.openai.com/plugins/deploy/submission ; https://github.com/anthropics/claude-plugins-official ; https://www.codebuddy.ai/docs/cli/release-notes/v2.30.0
- Source: https://geminicli.com/docs/extensions/releasing/
- What it settled: Gemini 发布附件使用平台专用名称且清单位于归档根目录。
- Source: https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md
- What it settled: Copilot 外部插件通过 Issue 提交并核实标签和提交。
- Source: https://cnb.cool/codebuddy/marketplace
- What it settled: CodeBuddy 官方市场接受插件 PR，并要求清单、README 和安全审查。

## In Scope

- 五平台目录适配、发布包、双语安装说明及 WorkBuddy 复用核实。

## Out of Scope

- Codex 公共目录精简版；自行承诺官方审核通过；擅自删除现有安装方法。

## Risks / Deferred Items

- 外部上架依赖新版本发布、账户权限和平台审核；无真实宿主时不把夹具测试称为真实验收。

## Open Questions

- 用户指定先支持 Gemini、Copilot、Claude Code、CodeBuddy、dsh 的收录接入；核实 WorkBuddy 能否复用 CodeBuddy 接入。Codex 功能受限目录版不属于本次实施范围。
