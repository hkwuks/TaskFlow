# 工作树归档与交接验证

## 本地复现

- 修复前的隔离仓库中，实际归档任务 B 传入继承在基线上的 A 后成功交接，B 的证据落到 A 的快照。
- 修复前已合并分支删除后，快照和原提交可读，恢复却以缺分支被拒。忽略文件冲突触发回滚后，原 Git 与证据恢复，状态从 `released` 变为 `unknown`。
- 修复版在基金估值仓库只读识别到 `2026-12-02-gold-rl-orderflow`、归档提交 `30b5a214b21002b96a758b287735065cb03e18f8` 和原归档分支 `archive/gold-rl-orderflow-20261202`。占用状态为 `released`。该提交不在该库 `origin/main` 历史里。真实基金估值仓库未执行交接，当前该仓库本地基线有未提交改动且与本地记录的上游分叉。

## Five-host entry verification

在 Windows Git Bash 下从各宿主实际配置渲染 `SessionStart` 命令。隔离的真实 Git 工作树收到模拟宿主事件。通过 `worktree-owner status` 检查恰好登记事件中的会话，再通过共享 `release` 检查释放。下列结果是发布配置入口和 Git 实测，宿主事件由夹具提供。

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 的 `SessionStart` 经 `run-hook.cmd` 的 Bash 入口返回上下文，并登记且释放夹具会话。未启动 Claude Code 交互会话。

## host-coverage/codex

- Evidence: `.codex-plugin/plugin.json` 指向 `hooks/hooks-codex.json`。该配置的 `commandWindows` 经过 Windows `cmd.exe` 和 `run-hook.cmd` 后返回上下文，并登记且释放夹具会话。本次修复也从当前 Codex 会话执行仓库的共享工作树测试，宿主事件仍由夹具提供。

## host-coverage/codebuddy

- Evidence: `.codebuddy-plugin/plugin.json` 指向 `hooks/hooks-codebuddy.json`。其 Bash `SessionStart` 返回上下文，并登记且释放夹具会话。未启动 CodeBuddy 交互会话。

## host-coverage/dsh

- Evidence: `dsh/index.js` 已挂接 `hooks/hooks-dsh.json` 的 Claude Code 形状配置。渲染后的 Bash 启动命令返回上下文，并登记且释放夹具会话。未启动真实 dsh 桥接会话。

## host-coverage/trae

- Evidence: `hooks/README.md` 指向可安装的 `hooks/hooks-trae.json`。夹具不提供 `cwd`，配置命令通过工作目录回退返回上下文，并登记且释放夹具会话。未启动 Trae 交互会话。
