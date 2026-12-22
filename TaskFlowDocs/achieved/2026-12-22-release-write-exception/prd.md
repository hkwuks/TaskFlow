# 为 TaskFlow 基础工作区写前防护设计可验证的发布例外，避免
> Task version: v2
> Status: completed

## Goal

为 TaskFlow 基础工作区写前防护设计可验证的发布例外，避免阻止合法发布文档编辑，同时防止通过自报发布绕过防护

## Task Kind

- Kind: capability

## Background / Confirmed Facts

- `RELEASE.md` 要求已授权发布在基础工作区准备，现有 `hooks/base-write-gate` 却不识别发布，阻断本次 `CHANGELOG.md` 修改。
- 根因、引入历史、旧待办及之前未拦截原因的不确定性见 `reference/investigation.md`。

## Requirements

- 用户明确请求发布即授权该次发布所需的准备操作；Agent 承接这一次授权，不另行要求用户签发文件许可。最终发布提交确认仍遵守仓库现行规定。

- 让用户授权的发布能按仓库发布流程准备，同时保留普通开发的工作树写入护栏。
- 不把 Agent 自报发布、文件后缀或同权限进程可伪造的本地状态当成独立的用户授权。
- 发布检查、版本一致性和发布提交批准不得被跳过；适配已支持宿主并明确不可观察入口的边界。

## Acceptance Criteria

- 对授权发布和非发布写入分别验证允许与拒绝；覆盖混合路径、并发、失败及取消恢复。
- 在真实可用宿主与夹具中区分证据；无法核实的授权和宿主事件不冒称已验证。
- 原发布任务在条件具备后继续，具体顺序按用户的选择执行。

## External Facts

- Depends on external facts: yes
- Source: https://learn.chatgpt.com/docs/hooks
- What it settled: Codex hooks can intercept observable host events; their availability does not establish a trusted user-authorization signal for every write path.
- Why not: 不适用。

## In Scope

- 仓库声明发布文件；Agent 在用户明确发布请求后登记当前会话，声明范围内写入不再重复询问。
- 保留既有单次文档许可；区分合成事件和真实宿主验证。

## Out of Scope

- 修改宿主权限系统、声称本地文件可抵御同权限进程、自动批准标签或远程发布；不改变无法观察的写入入口。

## Risks / Deferred Items

- Codex 不支持 Hook `ask`，因此 v2 不依赖该接口；七宿主的真实交互尚未全部验证。
- 会话记录依赖 Agent 忠实承接真实用户请求，同权限进程可以伪造；它不是独立身份认证。

## Open Questions

- Codex 当前没有可由 Hook 发起的确认弹窗；对本次发布仍需使用现有的用户签发许可。是否未来可自动承接对话授权取决于宿主提供可核验的授权信号。
