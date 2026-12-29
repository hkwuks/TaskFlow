# 宿主覆盖验证

本记录区分静态安装路径核对、测试夹具和真实宿主会话。未启动七个真实宿主会话。

## host-coverage/claude-code
- Evidence: .claude-plugin/plugin.json 指向根目录 skills；根 hooks/test-version-inheritance 的 Git、文件、混合和旧档案夹具通过。未在真实 Claude 会话执行新流程。

## host-coverage/codex
- Evidence: .codex-plugin/plugin.json 指向根目录 skills 和 hooks；根版本流程夹具通过。未在真实 Codex 会话执行新流程。

## host-coverage/codebuddy
- Evidence: .codebuddy-plugin/plugin.json 指向根目录 skills/taskflow 和 hooks；根版本流程夹具通过。未在真实 CodeBuddy 会话执行新流程。

## host-coverage/dsh
- Evidence: package.json 包含 hooks 和 skills；dsh/index.js 从包根的 skills 加载技能。根版本流程夹具通过，未在真实 dsh 会话执行。

## host-coverage/trae
- Evidence: hooks/README.md 指示从根目录复制 skills/taskflow 和 hooks；根版本流程夹具通过。未在真实 Trae 会话执行。

## host-coverage/gemini
- Evidence: tools/build-gemini win32 实际构建成功，构建结果中的版本脚本和技能文档与根目录 SHA-256 相同。未在真实 Gemini 会话执行。

## host-coverage/copilot
- Evidence: .github/plugin/marketplace.json 指向 .copilot-plugin；八份相关脚本和技能文档与根目录哈希一致。Copilot 副本此前的 Git、文件、混合、旧档案及索引移除夹具通过；最终副本的隐藏索引专项通过，最终文件与根目录哈希一致。未在真实 Copilot 会话执行。