# 宿主验证结果

## host-coverage/claude-code
- Evidence: `tools/test-agent-replay-config.py -v` 配置和守卫回放通过；PR #184 三平台 CI 通过。
- Limitation: 非真人宿主交互测试。

## host-coverage/codex
- Evidence: `tools/test-agent-replay-config.py -v` 配置和守卫回放通过；PR #184 三平台 CI 通过。
- Limitation: 非真人宿主交互测试。

## host-coverage/codebuddy
- Evidence: `tools/test-agent-replay-config.py -v` 配置和守卫回放通过；PR #184 三平台 CI 通过。
- Limitation: 非真人宿主交互测试。

## host-coverage/dsh
- Evidence: `tools/test-agent-replay-config.py -v` 桥接变量替换后的配置和守卫回放通过；PR #184 CI 通过。
- Limitation: 未执行真实宿主桥接。

## host-coverage/trae
- Evidence: `tools/test-agent-replay-config.py -v` 配置和守卫回放通过；PR #184 三平台 CI 通过。
- Limitation: 非真人宿主交互测试。

## host-coverage/gemini
- Evidence: `hooks/test-gemini-package` 三平台打包通过；`tools/test-agent-replay-config.py -v` 模拟配置命令通过；PR #184 CI 通过。
- Limitation: 未进行真实 Gemini 安装及 GitHub 页面标签显示测试。

## host-coverage/copilot
- Evidence: `tools/test-agent-replay-config.py -v` 配置和守卫回放通过；PR #184 三平台 CI 通过。
- Limitation: 非真人宿主交互测试。
