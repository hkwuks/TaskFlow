# 五宿主验证

本机验证使用共享脚本、Git 隔离夹具与宿主回放。

## host-coverage/claude-code

- Evidence: Claude Code 的 TaskFlow 生命周期调用共享 Bash checkpoint。使用真实 Git 的普通与嵌套子模块夹具核对共用脚本。

## host-coverage/codex

- Evidence: run-hook.cmd 在 Windows 执行 test-version-baseline，通过新子模块及原有版本、归档、工作树夹具。已纳入 Windows Hooks 冒烟。

## host-coverage/codebuddy

- Evidence: CodeBuddy 的共享生命周期调用同一 checkpoint，不需要宿主专属参数，真实 Git 夹具覆盖了共用入口。

## host-coverage/dsh

- Evidence: dsh 使用同一套 TaskFlow 生命周期命令，所需 Git 和 Bash 与已使用的共用实现相同，checkpoint 夹具通过。

## host-coverage/trae

- Evidence: Trae 通过插件中现有 TaskFlow CLI 检查 Git 版本，验证使用同一个共用脚本和子项目范围。
