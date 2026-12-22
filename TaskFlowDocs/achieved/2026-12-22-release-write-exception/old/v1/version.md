# Archived Version v1 — Plan — 为 TaskFlow 基础工作区写前防护设计可验证的发布例外，避免
> Task: 2026-12-22-release-write-exception
> Version: v1
> Status: superseded
> Archived: 2026-12-22 22:39 +0800
> Superseded by: v2
> Archive mode: file

## Change Summary
(Agent: summarize what changed between v1 and v2.)

## Archived Materials
- prd.md
- spec.md
- plan.md

## Restore
Read the archived v1 core docs from a new temporary restore root. Do not overwrite the current task root.

## Inheritance Baseline

- prd.md:5 | ## Goal
- prd.md:18 | ## Requirements
- prd.md:20 | - 让用户授权的发布能按仓库发布流程准备，同时保留普通开发的工作树写入护栏。
- prd.md:21 | - 不把 Agent 自报发布、文件后缀或同权限进程可伪造的本地状态当成独立的用户授权。
- prd.md:22 | - 发布检查、版本一致性和发布提交批准不得被跳过；适配已支持宿主并明确不可观察入口的边界。
- prd.md:24 | ## Acceptance Criteria
- prd.md:26 | - 对授权发布和非发布写入分别验证允许与拒绝；覆盖混合路径、并发、失败及取消恢复。
- prd.md:27 | - 在真实可用宿主与夹具中区分证据；无法核实的授权和宿主事件不冒称已验证。
- prd.md:28 | - 原发布任务在条件具备后继续，具体顺序按用户的选择执行。
- prd.md:37 | ## In Scope
- prd.md:39 | - 仓库声明发布文件；在可用宿主中，对当前会话的声明范围内写入请求用户确认。
- prd.md:40 | - 保持不支持确认的宿主为拒绝，并保留既有用户签发的单次文档许可；区分合成事件和真实宿主验证。
- prd.md:42 | ## Out of Scope
- prd.md:44 | - 修改宿主权限系统、声称本地文件可抵御同权限进程、自动批准标签或远程发布；不改变无法观察的写入入口。
- prd.md:46 | ## Risks / Deferred Items
- prd.md:48 | - Codex 尚不支持 Hook `ask`，对非文档发布文件没有同等的显式许可路径；文档仍需用户签发单次许可。
- prd.md:49 | - 每次受保护编辑均需宿主交互；无人值守模式可能拒绝请求。七宿主的真实交互尚未全部验证。
- spec.md:4 | ## Objective and Success Criteria
- spec.md:8 | ## Architecture Boundaries and Responsibilities
- spec.md:10 | - 发布过程定义可修改的文件、步骤和最终提交；护栏判定可观察的写入，不凭目标后缀或 Agent 自述放行。
- spec.md:11 | - 宿主事件、用户授权、流程状态和 Git 数据分别记录其来源；同权限本地状态不视为不可伪造的安全边界。
- spec.md:12 | - 宿主无法提供可核实的授权信号时，不声称具备该能力；保留可解释的显式处理方式。
- spec.md:14 | ## Project Structure / Affected Files
- spec.md:16 | - `hooks/base-write-gate` 作出写前决定；`hooks/capability-gate` 将决定转换为宿主消息格式。
- spec.md:17 | - `hooks/base-document-permit` 维护原有单次文档许可，并记录受会话及时间限制的发布意图；`.taskflow/release-files` 声明本项目允许请求确认的发布文件。
- spec.md:18 | - `hooks/hooks.json`、`hooks/hooks-codebuddy.json`、`hooks/hooks-dsh.json` 显式传入宿主身份；Copilot 沿用既有适配，Codex、Gemini 和未知身份不返回 ask。
- spec.md:19 | - `hooks/test-release-write-gate`、两套 smoke 入口及文档清单覆盖实现，`reference/hosts.md` 区分官方契约和合成测试。
- spec.md:21 | ## Interfaces, Data Flow, and Contracts
- spec.md:23 | - 仓库以 `.taskflow/release-files` 列出允许请求确认的发布文件路径。`base-document-permit release-begin` 按会话记录两小时有效的发布意图；`release-end` 撤销本会话意图。意图本身不是授权。
- spec.md:24 | - Claude Code、CodeBuddy、dsh 桥接及 Copilot 可交由宿主对每次操作请求用户确认；Copilot 无交互时拒绝。Codex 官方文档说明 PreToolUse `ask` 尚不支持，因此 Codex 保持拒绝，使用原有用户签发的单次许可。Gemini 和未验证宿主同样保守拒绝。
- spec.md:25 | - 仅允许范围内可解析文件编辑提出确认请求；跨范围、移动、删除、缺会话、过期或配置异常一律拒绝。底层本地文件不可作为同权限进程的安全边界。
- spec.md:27 | ## Invariants and Compatibility
- spec.md:29 | - 普通开发、混合目标、删除和移动不可借发布例外自动放行。
- spec.md:30 | - 覆盖已支持的七个 Agent；区分实际事件、合成事件和不可观察路径。
- spec.md:32 | ## Validation and Error Semantics
- spec.md:34 | - 覆盖发布范围内外文件、并发、过期、失败后重试与取消；中断后不得默默扩大允许范围。
- spec.md:35 | - 发布流程的版本检查、提交确认、标签和远程状态检查不因例外而降低。
- spec.md:37 | ## Code and Test Constraints
- spec.md:39 | - 原有 `grant` 仍只接受文档、单次消费，不能借此扩大已有许可。发布配置可以列代码或版本清单，但只能触发宿主确认，不能单凭配置直接放行。
- spec.md:40 | - 基础工作区之外、混合目标、无有效会话、过期记录、移动和删除均不得通过发布意图直接放行；不同会话独立记录。锁竞争应失败并重试，不得合并许可。
- spec.md:41 | - 保持现有 Git、版本、最终提交批准及发布检查；不改宿主配置目录，不将用户对计划的批准冒充对每项写入的宿主确认。
- spec.md:43 | ## Design Decisions and Alternatives
- spec.md:45 | - 优先使用已证实支持的宿主 `ask`，因为确认绑定正在执行的工具操作；发布意图仅用于选择此路径，不能证明用户身份。
- spec.md:46 | - 不向 Codex 发送 `ask`：官方文档明确该值尚不支持，可能导致 Hook 失败后调用继续。保留用户签发单次文档许可，并注明非文档编辑的限制。
- spec.md:47 | - 不使用会话文本、环境变量或同权限本地记录冒充不可伪造的授权；本地记录不构成对同权限进程的安全边界。没有可用交互时保守拒绝。
- plan.md:61 | ### Step 1 — Implement and verify [done]
- plan.md:67 |   - [x] 先覆盖授权、未经授权、混合目标、取消和并发的回归。
- plan.md:68 |   - [x] 项目限定发布文件范围；仅可核验授权时放行，不支持时显式授权。
- plan.md:69 |   - [x] 验证七宿主事件及发布流程，不扩大最终提交批准；真实宿主交互及 Codex 非文档限制见下。
- plan.md:70 | - Acceptance: 发布准备受控完成；普通开发、删除、移动及未授权写入仍被拦截。
