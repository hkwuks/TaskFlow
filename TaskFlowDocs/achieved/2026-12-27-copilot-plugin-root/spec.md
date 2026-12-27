# Spec — 隔离 Copilot 插件发布目录并恢复 Codex hooks 注册
> Task version: v1

## Interfaces, Data Flow, and Contracts

Copilot marketplace 指向同一发布标签中的 .copilot-plugin。发布时将共用脚本和 Skill 组装到包内。保留 Copilot 命名空间所需的 hook 配置。

## Invariants and Compatibility

保留 taskflow@taskflow 标识；其余宿主入口无变化，不改旧标签。

## Code and Test Constraints

验证独立包、事件回放、版本改写及 CI 分类。真实安装若无法验证需说明。
