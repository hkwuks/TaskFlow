# 发布写入护栏调查

- 2026-12-22：用户明确请求发布后，可观察的 `apply_patch` 修改基础工作区 `CHANGELOG.md` 被现有 `base-write-gate` 拒绝；此次未写入或发布。
- `RELEASE.md` 要求在基础工作区准备发布，`hooks/base-write-gate` 对 TaskFlow 基础工作区可观察写入默认拒绝，现有单次文档许可不自动识别发布。
- 历史提交 `ac51322` 首次引入护栏时已提示发布编辑可能被拦；提交 `14353aa` 引入仅由用户发放的文档许可，没有实现发布例外。
- `TaskFlowDocs/achieved/2026-11-09-main-write-guard/plan.md` 记录用户当时将发布例外延期至 `TF-20261109-ccbb96`。这是既有未完成项，而不是近期兼容性 PR 新引入。
- Codex 现有配置主要观察 `apply_patch`，其他宿主和工具的可观察范围不同；这可能解释过去发布未触发，但未经对应历史会话调用记录验证，不当成既定原因。
- `hooks/base-document-permit` 位于 Git 本地元数据，且 README 明确指出它不是抵御同权限进程的安全边界；不能把 Agent 自报发布或文件扩展名当作用户授权证据。
- Codex 官方 Hooks 文档 https://learn.chatgpt.com/docs/hooks 列出 UserPromptSubmit、PreToolUse 等事件，但没有在这些文档中发现可跨所有宿主验证“用户已授权本次发布”的通用签名或凭证。不存在证据不等于证明所有宿主都不支持；应逐宿主明确实际覆盖与回退。
- Claude Code https://code.claude.com/docs/en/hooks、Copilot CLI https://docs.github.com/en/copilot/reference/hooks-reference 和 Gemini CLI https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/reference.md 的事件与输入输出不同；同一授权设计不能假设所有宿主传入相同身份或审批事件。
