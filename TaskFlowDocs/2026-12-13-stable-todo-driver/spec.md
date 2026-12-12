# Spec — 插件升级后保持 Todo 合并驱动可用

> Task version: v1

## Objective and Success Criteria

让 repo 内的 Todo 合并在清理旧插件缓存后继续按 ID 运行。暂时无法修复失效配置时给出可执行提示，开工仍继续。

## Interfaces, Data Flow, and Contracts

在 Git 的共用元数据下保存归本 clone 所有的驱动副本。临时文件和目标同目录，成功备好副本后才更新 Git 配置。Git 调用时取得当前 checkout 的 common dir。现有驱动声明迁移失败时保留原配置并仅对已失效的配置提示；会话返回既有有效 JSON 提示，保留其他启动信息。

## Failure Modes and Rollback

- 将现有合并逻辑以自包含副本放入 Git common dir，普通和链接工作树共享。Git 配置动态定位本仓库副本，升级以原子替换刷新。
- 旧的 TaskFlow 缓存路径可以自动迁移。遇到已有失效配置且写入暂时失败时，明确提示并继续会话；不影响全局 Git 配置或跟踪文件。
- 驱动现有按 ID 合并与真正冲突行为保持。用当前仓库实际验证本地 Git 配置及驱动路径。

## Validation

真实 Git 合并保留两侧待办；删除旧缓存仍可运行。旧路径加配置锁能产生修复提示，解锁后启动自动恢复。
