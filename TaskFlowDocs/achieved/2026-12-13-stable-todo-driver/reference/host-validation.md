# 五宿主验证

本机验证使用共享脚本、Git 隔离夹具与宿主回放。

## host-coverage/claude-code

- Evidence: 检查 Claude Code 的 SessionStart 配置指向共用入口，运行了共享安装、提醒及真实 Git 合并的隔离夹具。

## host-coverage/codex

- Evidence: Windows 启动器运行 project-scope 的 Codex SessionStart 夹具，验证配置锁下的提醒、配置恢复及副本刷新。

## host-coverage/codebuddy

- Evidence: 核对 CodeBuddy 启动接线走共用 session-start，与已经通过的共用安装器、锁和合并夹具相同。

## host-coverage/dsh

- Evidence: 既有 test-host-parity 事件夹具通过。dsh 共用启动链能调用同一个安装器，真实 Git 合并与缓存清理夹具通过。

## host-coverage/trae

- Evidence: Trae manifest 的 SessionStart 走共用启动器。以共用 SessionStart 及 Git 夹具验证已配置驱动不可用时的提示和恢复。
