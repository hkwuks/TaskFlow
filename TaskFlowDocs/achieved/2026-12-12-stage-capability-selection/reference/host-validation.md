# 五宿主验证

2026-12-12 在 Windows 工作树运行。下列测试执行了仓库插件声明的 Hook 命令或回放了宿主事件。验证范围是事件接入和共享规则。原生界面和其他机器平台的验证留给发布后的宿主试用与远端 CI。

## host-coverage/claude-code

- Evidence: 跑通 hooks/smoke-test 的宿主契约段，Claude Code 的 Write 事件携带 tool_input.file_path 时触发首写检查。hooks/test-capability-context 验证 Skill 的成功调用只绑定到匹配阶段和会话。

## host-coverage/codex

- Evidence: hooks/smoke-test-windows.ps1 的 Codex Hook 命令、Windows 启动参数和首写检查均通过。hooks/smoke-test 的宿主契约段另外回放 apply_patch，验证阶段文档会被核对、普通文件按原路线处理。

## host-coverage/codebuddy

- Evidence: 跑通 hooks/smoke-test 的 CodeBuddy 插件声明，用 PreToolUse 检查首写、用 PostToolUse 接收选定 Skill 的结果，确认匹配调用后的 PRD 能继续。

## host-coverage/dsh

- Evidence: 跑通 hooks/smoke-test 的 dsh SessionStart 命令和共享事件诊断配置检查。hooks/test-host-parity 验证 dsh 的小写 skill、write 和 apply_patch，以及实际使用但不可观察时的显式登记。

## host-coverage/trae

- Evidence: 跑通 hooks/smoke-test 的 Trae 宿主段，执行 SessionStart、PreToolUse 及 PostToolUse 配置命令。首写在缺记录时拒绝，匹配 Skill 结果后放行。
