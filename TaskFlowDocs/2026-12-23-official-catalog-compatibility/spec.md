# Spec — Prepare official plugin catalog compatibility and clarify installation for all s
> Task version: v1

## Objective and Success Criteria

- 同一版本可按各宿主官方机制发现和安装，用户能够从双语文档辨别目录来源与验证范围。

## Architecture Boundaries and Responsibilities

- 本任务改变插件打包和仓库安装文档，不改变 TaskFlow 给其他项目生成的默认规则。
- 底层 `session-start`、`capability-gate` 等脚本由多个宿主复用；`hooks/hooks.json` 是 Claude 形态的接线配置，Gemini 扩展也使用同一路径，不能直接覆盖。各宿主的事件、路径变量和启动 shell 不同，保留脚本复用并验证接线。
- GitHub 和 Gemini 官方目录由对应平台管理；TaskFlow 自有市场与官方目录不是同一回事。

## Project Structure / Affected Files

- `README.md`、`README.zh-CN.md`：拆分宿主安装、版本和限制说明。
- `tools/build-gemini`、`tools/build-gemini-release`、`hooks/test-gemini-package`、发布构建及相关清单：验证后确定改动范围。
- 七宿主运行时配置与各自测试：回归既有入口。

## Interfaces, Data Flow, and Contracts

- Gemini 官方支持按平台选择 Release 附件：`win32.taskflow.zip`、`linux.taskflow.tar.gz`、`darwin.taskflow.tar.gz`，每个归档根为 `gemini-extension.json`、`hooks/hooks.json` 和 `skills/`。复用现有打包脚本选择正确平台配置，避免修改 Claude 根 Hook；提交前验证画廊发现与 Release 安装实际行为。来源：https://geminicli.com/docs/extensions/releasing/
- Copilot 官方外部目录通过 Issue 接受公开 GitHub 仓库，准备版本标签及对应 SHA、许可证和元数据；目录选择的 Hook 必须与实际 CLI 插件入口匹配。来源：https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md
- Claude 使用现有 `.claude-plugin/plugin.json` 和 `hooks/hooks.json`，官方目录通过 https://claude.ai/directory/manage 提交；记录账号资格与审核需求。
- CodeBuddy 官方市场接受带 `.codebuddy-plugin/plugin.json`、README 和安全审查的 PR：https://cnb.cool/codebuddy/marketplace 。核对 WorkBuddy Enterprise 官方市场 `codebuddy-plugins-official` 与插件格式；真实 WorkBuddy 桌面宿主仍须验收：https://cloud.tencent.com/document/product/1831/137031 和 https://cloud.tencent.com/document/product/1831/137036 。
- dsh 使用现有 `package.json` 中 `dsh.bundle`，官方推荐 `dsh-plugin` 主题发现；社区目录通过 YAML 条目和 PR 收录，不能标为官方：https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/blob/main/contributing.md

## Invariants and Compatibility

- 不额外要求用户为同一发布维护第二个标签或提交编号；如官方目录要求提交时提供 SHA，则以现有标签对应的提交为证据。
- 不声称事件夹具等同真实宿主交互验证。

## Validation and Error Semantics

- 产物缺少根清单、版本不一致或指定平台 Hook 不匹配时，发布检查失败；不覆盖已存在的输出目录。
- 外部目录尚未接受时文档不得显示已收录；市场审核或账户权限缺失时记录未完成，不改称成功。

## Code and Test Constraints

- 使用既有测试与发布工具；对新增行为先写失败用例，包含版本、平台、压缩包根路径、不同宿主的 Hook 隔离。
- 回归 claude-code、codex、codebuddy、dsh、trae、gemini、copilot 七宿主；WorkBuddy 的独立真实验收另记。

## Design Decisions and Alternatives

- Gemini 优先使用官方平台发布附件而非改写仓库根共享 Hook；先确认画廊发现和 Release 安装语义，若官方只扫描仓库根，则保留阻断并调整设计，不声称已解决。

## Open Questions

- Gemini 画廊对发布附件自动发现、版本固定安装及 Windows PowerShell Hook 的端到端行为须以真实宿主验证；Codex 目录版不在本任务内。
- Gemini CLI 0.74.1 的本地回退模拟中，含 Claude 形态接线的混合配置可安装，但启动会出现 PowerShell `Unexpected token`；Claude Code 2.1.311 对 `BeforeAgent` 报未知事件并忽略。不得把配置 JSON 机械拼接或仅凭安装成功视为通过。
- Gemini 上游已提出 `hooksDir` 配置以解决多宿主同路径冲突，但 PR 仍未合并，不能将该提案当作已发布能力：https://github.com/google-gemini/gemini-cli/pull/25008 。
- 已核实 context-mode 的另一种现成布局：仓库根 `hooks/hooks.json` 为 Gemini；Claude 市场条目指向自包含的 `plugins/claude-code` 子目录，该子目录通过清单显式指定 Claude Hook。来源：https://github.com/mksglu/context-mode/blob/main/.claude-plugin/marketplace.json 、https://github.com/mksglu/context-mode/blob/main/plugins/claude-code/.claude-plugin/plugin.json 。本任务须验证该布局与单标签发布、完整插件缓存和其余宿主相容；不能假定外部脚本引用在子目录缓存中可用。
- Superpowers v7.1.0 的 Gemini 清单通过 `GEMINI.md` 加载 Skill；Gemini CLI 0.74.1 的隔离对照中，与其相同的 `SessionStart` matcher `startup|clear|compact` 未触发，去掉 matcher 的同一探针触发，`BeforeAgent` 也触发。CLI 的 `matchesTrigger` 使用精确相等，不应把该正则形态视为 Gemini 事件兼容的证明。
