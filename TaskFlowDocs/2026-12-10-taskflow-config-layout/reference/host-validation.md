# 五宿主验证

本次验证覆盖各宿主的配置入口、共享项目解析和事件夹具。`test-project-scope` 核对当前声明和迁移提示，`test-project-workspace` 核对旧归档和新基线的交接。本地 `test-reuse-worktree` 也通过，确认失败恢复和原任务证据保留。

代码提交 `85ebd99` 的 Ubuntu、macOS 和 Windows 冒烟均已通过。[Hooks CI](https://github.com/hkwuks/TaskFlow/actions/runs/48489639745)

## host-coverage/claude-code

- Evidence: `hooks/hooks.json` 的 SessionStart 通过启动脚本进入 `hooks/session-start`。Hooks 的 Bash 冒烟和项目路由夹具覆盖该共享入口。

## host-coverage/codex

- Evidence: `hooks/hooks-codex.json` 连接共享项目解析。Windows 冒烟执行了配置中的 Windows 启动命令。项目范围夹具验证从子目录启动和旧文件迁移提示。

## host-coverage/codebuddy

- Evidence: `hooks/hooks-codebuddy.json` 指向共享会话入口。Bash 冒烟执行 CodeBuddy 的阶段门禁和调用记录夹具，确认迁移后的共享脚本仍可走这些配置入口。

## host-coverage/dsh

- Evidence: `dsh/index.js` 和 `hooks/hooks-dsh.json` 连接共享入口。本地 `test-host-parity` 通过，Bash 冒烟执行 dsh 的实际配置启动命令及事件夹具。

## host-coverage/trae

- Evidence: `hooks/hooks-trae.json` 通过共享启动器调用会话入口。Bash 冒烟执行 Trae 配置的 SessionStart 和能力门禁事件夹具。
