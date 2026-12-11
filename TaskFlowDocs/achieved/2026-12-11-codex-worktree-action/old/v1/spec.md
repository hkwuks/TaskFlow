# Spec — Codex 项目 Action 创建 TaskFlow 工作树
> Task version: v1

## Objective and Success Criteria

一次登记 Action 后，任意新 TaskFlow 任务都可让用户在原 Codex 聊天中直接触发项目内准备。`prd.md` 的 A1 至 A5 以 Git 登记、请求归属、现有 Action 和真实宿主证据验收。

## Architecture Boundaries and Responsibilities

- TaskFlow 项目工作区入口负责准备请求并验证返回的 checkout。通过既有项目解析区分仓库和 TaskFlow 子项目。
- Codex 原生本地环境界面负责持久保存 Action，集成终端负责用户触发。Action 命令作为参数调用 TaskFlow，数据文件始终按字段读取，不执行文件内容或拼接 shell。
- `task-workspace start` 负责基线、复用和创建。工作树账本继续绑定原聊天 ID，关联现有 checkout 使用当前 Codex 的附件能力，Agent 后续命令使用已核验的目录。

## Project Structure / Affected Files

- `hooks/task-workspace` 及必要的同级入口、`hooks/smoke-test` 和该入口的回归测试。
- `skills/taskflow/SKILL.md`、`skills/taskflow/references/runtime.md` 和 `hooks/README.md` 记录安装、触发、接续及失败恢复。
- 配置与请求为项目本地操作。保留其他 Codex Action，插件无需更改用户全局环境。

## Interfaces, Data Flow, and Contracts

- **准备**：输入当前仓库中的已声明项目、会话 ID、经过 Git 校验的分支及基线名称。按仓库和会话登记本机请求。请求写在项目已有忽略的工作树控制目录，不修改工作树或分支，不从请求读取可执行命令。忽略规则或目录安全无法确认时明确停止。
- **登记**：TaskFlow 提供供项目原生界面保存的命令。命令定位受信任的 TaskFlow 安装，避免每个任务改 Action。验证 Windows Git Bash 与 Unix Bash；验证升级后入口选择或明确诊断固定安装失效。以本机实测的原生 UI 保存结果为准，不直接重写现有 TOML。
- **触发**：用户点击。若终端有原聊天 ID，精确匹配。若没有且多个候选，先列分支与基线，按显式选择执行。先取得请求锁，再运行现有入口；共享基线仍在动作时核验。
- **接续**：原聊天使用同一 ID 查询。只接受同仓库、同项目、同分支、同工作树身份且具有 TaskFlow 核验记录的结果。核验通过后关联 checkout，并使用其实际目录继续。附件本身不作为工作目录或占用的凭证。

拟定入口归在 `task-workspace action` 下。`command` 输出项目中可注册的命令；`prepare <branch> [base]` 生成请求；`run` 只由用户触发的终端调用；`status` 在原聊天读取并核验请求结果；`clear` 在接续成功或取消后清理当前聊天请求。实际交互选择只接受当前列表中的显式选项。用普通退出码区分成功、需要输入和流程阻塞。

## Invariants and Compatibility

- 工作树只通过 TaskFlow 的既有直接创建／复用流程准备，不创建临时托管副本。基线可为非 `main`。
- 请求按会话隔离，记录只在本地，单次触发持锁；重复成功已有结果可核验重读。
- 不扩展 Codex 权限，不自动触发 Action。不改变已支持的五个 Agent 的普通 `task-workspace start` 路径，无需新增解释器依赖。

## Validation and Error Semantics

- 请求缺失、会话无匹配、选择非法、仓库身份变化及已有分支冲突均在运行前报出。失败和中断保留请求，退出输出足够定位原因且不含秘密。
- 第二次点击先核验完整 Git 与 TaskFlow 记录。存在可验证的 checkout 则复用该结果。只存在部分产物或身份证据冲突时，停止并保留原样，由原聊天检查恢复。

## Code and Test Constraints

- 接入真实宿主前，先在本仓库回归用例覆盖选择、并发、重试、错误返回和既有入口。为真实 Windows Codex Action 留存点击前后 Git 登记和原聊天关联的证据。
- 产品能力做在 TaskFlow 插件。Codex 原生 UI 的可用性作为集成验收单独核验。CI 不具备真实界面时以受控入口测试补充，实际桌面结果仍单列。

## Design Decisions and Alternatives

- 用户确认按项目安装一次、按会话优先匹配、无法区分时由用户选择、失败保留并重验。采用原生 UI 登记保留已有配置，避免依赖未承诺的外部覆盖和刷新行为。

## Open Questions

- 真实桌面终端是否传递聊天 ID，在步骤 3 观测并以经过测试的分支选择路径覆盖缺失情况。
