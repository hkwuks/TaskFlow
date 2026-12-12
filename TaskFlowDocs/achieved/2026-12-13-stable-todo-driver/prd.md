# PRD — 插件升级后保持 Todo 合并驱动可用

> Task version: v1
> Status: completed

## Goal

让 repo 内的 Todo 合并在清理旧插件缓存后继续按 ID 运行。暂时无法修复失效配置时给出可执行提示，开工仍继续。

## Task Kind

- Kind: defect

## Background / Confirmed Facts

当前仓库已启用 v1.3.7，Git 的 merge.taskflow-todo.driver 仍引用已删除的 v1.3.0 安装脚本。前次处理 #171 时从 Git 收到找不到合并脚本的错误。隔离夹具也复现了 config.lock 阻塞更新时安装器静默退出。

## Requirements

- 将现有合并逻辑以自包含副本放入 Git common dir，普通和链接工作树共享。Git 配置动态定位本仓库副本，升级以原子替换刷新。
- 旧的 TaskFlow 缓存路径可以自动迁移。遇到已有失效配置且写入暂时失败时，明确提示并继续会话；不影响全局 Git 配置或跟踪文件。
- 驱动现有按 ID 合并与真正冲突行为保持。用当前仓库实际验证本地 Git 配置及驱动路径。

## Acceptance Criteria

真实 Git 合并保留两侧待办；删除旧缓存仍可运行。旧路径加配置锁能产生修复提示，解锁后启动自动恢复。

## External Facts
- Depends on external facts: no
- Why not: 结论以 `hooks/install-git-hygiene`、本 clone 的 Git 配置和本地 Git 合并夹具 为准。

## In Scope

修改 `hooks/install-git-hygiene`、`hooks/session-start`、现有测试及相应运行文档。验证后只修复当前 clone 的 TaskFlow Git 配置。

## Out of Scope

发布和其他两条独立修复。

## Risks / Deferred Items

使用本地 Git 和宿主事件夹具验证，实际宿主返回字段未实测的位置单独说明。
