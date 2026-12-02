# 按标签安装同版本 TaskFlow
> Task version: v1
> Status: completed

## Goal

使 Claude Code 和 Codex 通过任务仓库的公开 vX.Y.Z 标签安装同一版本 TaskFlow。

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- 当前发布先在载荷提交创建 vX.Y.Z，再更新市场目录。实际 v1.3.0 标签里的目录仍指向 v1.2.10。
- Claude Code 和 Codex 读取同一份 Git 市场目录。CodeBuddy 的独立市场目录同步固定到同一载荷。

## Requirements

- 单个公开标签 vX.Y.Z 指向包含正确目录和同版插件的提交。目录只记录这个版本 ref。
- 由现有 release-version 一次写入两份目录的 ref。发布前验证标签、两份目录和插件版本一致，原子推送 main 与该标签。
- 双语安装指南给出官方支持的固定目录版本方式。

- 逐一核对 Claude Code、Codex、CodeBuddy、dsh 和 Trae 的安装方式。用户只需提供版本标签，必要时由宿主或本地 Git 从标签解析安装目标。

## Acceptance Criteria

- 临时 Git 仓库里的正常发布通过校验。缺标签、同名分支、目录 ref 过旧、附带冗余 SHA 或清单版本不匹配时拒绝。
- 两份目录由公共标签读取时都指向匹配版本。已存在的发布标签无需改动，正常开发的既有发布检查继续工作。

## External Facts

- Depends on external facts: yes
- Source: https://code.claude.com/docs/en/plugins/install
- What it settled: Claude Code 使用 #ref 固定市场目录。
- Source: https://code.claude.com/docs/en/plugins/marketplace-reference
- What it settled: Claude Code 的 Git 插件源支持只指定分支或标签 ref。
- Source: https://developers.openai.com/plugins/build/plugins
- What it settled: Codex 使用 --ref 固定市场目录，Git 插件源支持只指定 ref。
- Source: https://www.codebuddy.ai/docs/cli/plugin-marketplaces
- What it settled: CodeBuddy 可从已检出的本地仓库注册市场。隔离试装读回所选标签的版本。

## In Scope

- 未来发行标签拓扑、发布检查和安装说明。

## Out of Scope

- 执行正式发布或改写历史标签。

## Risks / Deferred Items

- Claude Code、Codex 和 CodeBuddy 已在隔离配置中读回所选标签的插件版本。dsh 和 Trae 分别记录可验证的入口和限制。

## Open Questions

- 无。
