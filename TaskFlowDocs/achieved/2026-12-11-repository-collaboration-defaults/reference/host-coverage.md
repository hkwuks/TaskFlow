# v1 宿主和配置验证

## host-coverage/claude-code
- Evidence: Windows Git Bash 读取 Claude Code 的发布钩子清单，通过 run-hook.cmd 回放带 cwd 的 UserPromptSubmit 事件。从项目外获得目标预检命令，再对实际 TaskFlow Git 根运行它，核实 PR 模板、Issue 表单和 Hooks 工作流路径。
- Boundary: 使用合成宿主事件和实际共享命令，未操作 Claude Code 客户端界面。

## host-coverage/codex
- Evidence: 核对 Codex 发布钩子并回放 UserPromptSubmit，从项目外读取预检指引。另通过 Windows run-hook.cmd 启动 repo-rules assets discover，确认实际仓库中的 PR 模板、两份 Issue 表单和 Hooks 工作流。
- Boundary: 验证命令及事件接线，没有在 Codex 界面创建远端 Issue 或 PR。

## host-coverage/codebuddy
- Evidence: 核对 CodeBuddy 钩子清单，通过 Bash 回放 UserPromptSubmit，按提示对实际 Git 根运行共享预检，核实模板及工作流的仓库相对路径。
- Boundary: 使用合成宿主事件和实际共享命令，未操作 CodeBuddy 客户端界面。

## host-coverage/dsh
- Evidence: 通过发布清单及 run-hook.cmd 回放带 cwd 的 dsh 事件，从项目外获得开工指引并核实实际仓库三类资产。test-host-parity 独立通过。
- Boundary: 使用 dsh 桥接的合成事件及实际共享命令，未远端发布。

## host-coverage/trae
- Evidence: 核对 Trae 清单和 run-hook.cmd，回放缺少 cwd 的事件，通过显式目标命令定位实际仓库三类资产。
- Boundary: 使用合成宿主事件和实际共享命令，未操作 Trae 客户端界面。

## 平台与交付

- test-repository-assets 在 Windows Git Bash 通过。覆盖 GitHub/GitLab、混合远端、Git 根和子项目、大小写路径、跳过配置文件本身和保持已有模板。
- 仅有标题、注释、占位、空清单或表头的正文被拒。有效中文正文与写有验证证据的正文通过。
- test-remote-todo-create 通过 GitHub/GitLab 模拟 API，空稿拒绝发生在记录及发送前。
- 两个平台均用已跟踪的 Bash 脚本生成 CI。夹具实际运行生成配置所调用的命令，分别验证成功和失败，并拒绝未跟踪或 Bash 语法不完整的脚本。
- TaskFlow 的 Bug 和功能 Issue 表单通过 YAML 解析及必填字段检查。Skill 格式、两个 Hooks 清单和 Git 差异检查通过。既有 PR 模板及 Hooks 流水线定义没有改动。
- 本地验证没有运行 GitHub Actions 的三平台矩阵。新回归已加入既有 Bash、Windows 冒烟。PR 发布后核对该矩阵。
