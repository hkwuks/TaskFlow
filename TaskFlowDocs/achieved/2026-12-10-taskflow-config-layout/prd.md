# 将 TaskFlow 项目声明迁到 .taskflow/projects
> Task version: v1
> Status: completed

## Goal

将 TaskFlow 项目声明迁到 .taskflow/projects 并保留历史工作树核实

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- v1.3.3 在仓库根的 `.taskflow-projects` 逐行声明项目。当前解析和按提交核实都读取这个路径。
- 用户选择用仓库根的 `.taskflow/` 容纳多种配置，把项目声明放到 `.taskflow/projects`，并按现有三段版本发布 v1.3.4。
- 旧工作树可能仍指向包含旧声明的 Git 提交。归档核实需要能读回该提交的声明。

## Requirements

1. 将 `.taskflow/projects` 作为当前工作区的项目声明入口，保留项目路径的逐行格式和现有项目边界规则。
2. 仅有旧声明时提示用户迁移，并停止当前项目路由，避免按仓库根继续写入。两份声明同时存在时以新文件为准，并提示清理旧声明。
3. 在核实历史提交、归档工作树与交接时允许读取该提交中的旧声明。这些读取仅用于核实既有归属。
4. 双语 README 和 Skill 指向新入口，说明迁移和工作树恢复。功能合并后，再按仓库流程准备 v1.3.4。

## Acceptance Criteria

- A1：两个新声明的项目分别解析到自己的 Todo 和任务目录。普通子目录继续选择仓库根或匹配的上级项目，独立嵌套 Git 仓库继续自行解析。
- A2：仅旧文件的工作区收到可执行的迁移提示，不能写错目录。两份文件并存时只使用新声明。非正常路径和越界项目由现有边界检查拦住。
- A3：旧提交的正常声明仍能核实，旧归档工作树能在既有归属、占用和基线条件成立时交接给使用新声明的任务。
- A4：双语文档、Skill 和五宿主的共享入口验证覆盖相同配置语义。合并后的实际 CI 和版本安装验证写入各自记录。

## External Facts

- Depends on external facts: no
- Why not: `hooks/project-scope` 定义当前和历史项目归属，`hooks/reuse-worktree` 使用 Git 对象核实交接，`RELEASE.md` 和 `hooks/release-version` 规定三段补丁版本。

## In Scope

- 共享项目解析、历史 Git 声明核实、归档归属检查、对应回归测试和迁移说明。

## Out of Scope

- 后续配置文件格式属于各自的功能。文档搬迁由项目维护者安排。版本元数据在合并后按 RELEASE.md 准备。

## Risks / Deferred Items

- 需要在测试中区分当前旧工作区拒绝路由、历史旧提交只读核实和已迁移的新配置。

## Open Questions

- 配置位置、旧格式的读取范围和补丁版本均已由用户确认。
