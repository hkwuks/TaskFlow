# 工作树入口与五宿主验证

2026-12-12 在 Windows 运行真实 Git 夹具，结合仓库已有的共享入口和宿主事件用例。此处的五宿主覆盖指共享 CLI、配置和事件回放。原生设置页与正式菜单端到端验收继续由 TF-20261211-9b4151 跟踪。

## host-coverage/claude-code

- Evidence: hooks/hooks.json 配置保持原样。运行 hooks/test-codex-worktree-action 时，claude-code 会话身份直接进入 task-workspace start，传给共享入口的工作树目录正确。

## host-coverage/codex

- Evidence: Windows 的 run-hook.cmd 启动 test-codex-worktree-action 集成测试，默认 .worktrees、已有的 .worktree 和显式 workspace-checkouts 都能创建、回读和重复运行。运行环境的目录变量不同，已准备的目录仍生效。Windows 生命周期及首写门已通过。

## host-coverage/codebuddy

- Evidence: hooks/hooks-codebuddy.json 配置保持原样。Action 夹具验证 codebuddy 会话仍直接进入共享 start，证据显示共用入口保留目录和基线参数。

## host-coverage/dsh

- Evidence: hooks/test-host-parity 事件夹具通过。Action 回归中的 dsh 会话使用原有共享 start，宿主接线保持原样。

## host-coverage/trae

- Evidence: hooks/hooks-trae.json 配置保持原样。Action 夹具验证 trae 会话走既有共享 start，项目作用域和目录参数均通过本地检查。

## Legacy request and directory boundaries

- 原始版本在仅使用 .worktree 的项目准备 Action 时，要求忽略 .worktrees 后才继续。改动后的同一集成用例通过。
- 原有格式的请求退出并提示重备。单独使用真实 Git 工作树和旧请求验证重备及接续，原请求摘要、Git 工作树登记和目标路径均保留。
- Windows 目录联接探针被拒绝，目标目录中未产生请求。非法父目录名和已经存在的未忽略文件分别被拒绝。嵌套请求存储由自己的忽略规则覆盖，Git 状态为空。
