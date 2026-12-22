# 宿主兼容性核查

核查日：2026-12-22。版本按各官方最新稳定发布或 npm `latest`，dsh 自称开发预览。官方文档核对不代表在该版本真实运行成功。

| 宿主 | 官方最新版本或状态 | 已核对的契约与限制 | 真实宿主结果 |
| --- | --- | --- | --- |
| Claude Code | [2.1.354](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) | [Hook 参考](https://code.claude.com/docs/en/hooks)仍列出 SessionStart、PreToolUse、PostToolUse。 | 隔离 npm 缓存运行最新版 `plugin validate .` 通过；真实对话未测。本机原有 2.1.311。 |
| Codex CLI | [0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0) | [Hook 参考](https://learn.chatgpt.com/docs/hooks)需用户信任；当前仓库对真实工具身份的覆盖仍标为未核实。 | 隔离缓存启动 0.179.0；真实插件会话未测。本机原有 0.177.4。 |
| CodeBuddy Code | 2.191.3，官方 npm `@tencent-ai/codebuddy-code` latest | [Hook 参考](https://www.codebuddy.ai/docs/cli/hooks)包含插件根变量及 PreToolUse。 | 隔离配置运行最新版插件清单校验通过；市场清单通过但提示建议填写版本。真实对话未测。 |
| dsh | 0.3.0-rc.4，官方 npm `@deepseek-ai/dsh` latest | [桥接文档](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/experimental/hooks-claude-code/README.md)列出 configPath、pluginRoot 和支持的事件。当前 Node 24.15.0 低于该包要求的 24.22.3 或 26.13.1。 | 原包在隔离宿主启动时报缺少桥接包；声明桥接包和协议依赖后，候选包使用 Node 24.22.3 启动且无插件未激活警告。真实 Agent 会话及 Hook 触发未测。 |
| Trae | [官方更新页](https://www.trae.ai/changelog)未提供可核实版本 | 现有 runtime.md 的接入说明仍是文档推断；未找到足以判定最新版兼容性的运行证据。 | 未实测。 |
| Gemini CLI | [0.74.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1) | [扩展规范](https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/reference.md)固定 hooks/hooks.json；[事件规范](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/reference.md)使用 BeforeTool 和顶层 decision。 | 隔离配置实际安装并列出 Skill；手动调用安装副本的 Windows 启动器得到拒绝。未登录的完整 Agent 会话未测。 |
| Copilot CLI | [1.0.129](https://github.com/github/copilot-cli/releases/tag/v1.0.129) | [Hook 参考](https://docs.github.com/en/copilot/reference/hooks-reference)列出 PascalCase 输入和顶层决策；命令式用户提示 Hook 不注入输出。云端默认不安装插件。 | 隔离配置的真实会话日志记录 SessionStart 注入了 TaskFlow 上下文；另一会话加载了 TaskFlow Skill 并因任务选择未定而没有调用写工具。真实写前拒绝尚未实测，模拟输入见 host-parity。 |

已执行的本地夹具及命令见上层 plan.md；不能从文档或模拟事件推断最新版已兼容。

## host-coverage/claude-code

- Evidence: Latest CLI plugin validation passed; host-parity covers the existing event adapter. No actual conversation was run.

## host-coverage/codex

- Evidence: Latest CLI started; host-parity covers its configured events. No actual plugin session was run.

## host-coverage/codebuddy

- Evidence: Latest CLI plugin and marketplace validation passed; host-parity covers its event adapter. No actual conversation was run.

## host-coverage/dsh

- Evidence: The candidate package activated in an isolated latest dsh host; host-parity covers the bridge. No actual Agent tool event was run.

## host-coverage/trae

- Evidence: Host-parity exercised the existing configured launcher and event fixtures; the latest Trae runtime and version could not be verified.

## host-coverage/gemini

- Evidence: Latest CLI installed the extension and listed its skill; the packaged launcher and native event fixtures passed. Authenticated conversation was not run.

## host-coverage/copilot

- Evidence: Latest CLI loaded the plugin and injected SessionStart context in a real session; native pre-write event fixtures passed. A real write hook was not observed.
