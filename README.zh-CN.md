<div align="center">

# TaskFlow

### 为编码 Agent 保存可追溯的任务决策。

**本地 Markdown · 显式批准 · 可恢复设计历史**

[![工作流：Skill](https://img.shields.io/badge/工作流-Skill-0f766e?style=for-the-badge)](skills/taskflow/SKILL.md)
[![存储：本地 Markdown](https://img.shields.io/badge/存储-本地%20Markdown-1d4ed8?style=for-the-badge)](skills/taskflow/references/artifacts.md)
[![许可证：AGPL-3.0](https://img.shields.io/badge/许可证-AGPL--3.0-e11d48?style=for-the-badge)](LICENSE)

[English](README.md) · **中文说明** · [验证与 CI](#验证与-ci)

<img src="assets/taskflow-workflow.svg" alt="TaskFlow 工作流：规划、待批准、实施、检查、完成；重大变化会归档旧版本并重新批准。" width="100%" />

</div>

## 可选诊断日志

TaskFlow 诊断日志默认关闭。在相关仓库中请 TaskFlow Agent 启用诊断日志，或运行 `bash <已安装的 TaskFlow 路径>/hooks/diagnostic-log enable` 启用，运行 `bash <已安装的 TaskFlow 路径>/hooks/diagnostic-log disable` 停止记录；使用 `bash <已安装的 TaskFlow 路径>/hooks/diagnostic-log export /path/to/new-file.jsonl` 导出到新的本地文件，导出不会自动上传；导出目标所在文件系统须支持硬链接。日志只保存固定事件类别、结果类别和 UTC 时间，不记录提示词、命令、路径、代码、个人信息、工具输出或任意能力名称。日志达到约 1 MiB 后停止写入；记录异步执行，事件可能丢失。对于少数固定技能名，只从 shell 命令中提取“被提及”的固定类别，不保存命令；被提及不代表读取成功。各宿主可提供的事件不同；缺少记录不能证明未使用能力，也不能解释模型选择原因。


> [!IMPORTANT]
> **TaskFlow 是流程约定，不是 Agent。** 它不选择工具、也不替 Agent 决策。它可与宿主/工具链 hook（Claude Code、Codex CLI、CodeBuddy、dsh、Trae、Gemini CLI 和 Copilot CLI）协作做有边界的记账和上下文摘要；hook 绝不写核心文档、绝不代为批准。它为人和 Agent 提供一个共同的、可检查的地方，记录任务是什么以及它如何变化。

## 它解决什么问题

Agent 可以很快交付代码，但代码背后的决策经常留不住：

| 没有持久任务记录 | 使用 TaskFlow |
| --- | --- |
| 需求、设计、计划散落在聊天和临时文件里 | 一个任务目录集中保存 PRD、Spec、Plan 和验证 |
| 新会话不知道哪些结论已确认 | 状态与批准记录明确可见 |
| 需求修改覆盖原设计，无法找回 | 重大变化先归档 `old/vN/`，再创建新版本 |
| 多人/多 Agent 按不同理解继续工作 | 共享同一份任务事实和版本边界 |
| 代码完成了，但取舍和验证过程消失 | 任务目录可随 Git 审查、交接和恢复 |

## 核心模型

```text
TaskFlowDocs/YYYY-MM-DD-short-slug/
├── prd.md          # 做什么 / 为什么 / 范围 / 验收
├── spec.md         # 怎么做 / 契约 / 取舍       （大型任务才需要）
├── plan.md         # 批准 / 步骤 / 验证 / 回滚
├── sessions.md     # 交接与恢复上下文           （可选）
├── reference/      # 调研与证据                 （可选）
└── old/vN/         # 被替代的逻辑版本             （可选）
```

这些文件刻意保持朴素：人能阅读，Agent 能加载，Git 能 diff，项目无需额外服务即可保存历史。

## 各部分如何协作

```mermaid
flowchart TD
    Request[开发需求] --> Intake[Todo 收录与任务选择]
    Intake --> Worktree[任务分支与 worktree]
    Worktree --> Define[PRD 与可选的 Spec]
    Define --> Plan[Plan 计划]
    Plan --> Review[计划审核：覆盖、验证、层次归属]
    Review -->|可行| Approval[用户批准]
    Review -->|需要修订| Plan
    Approval --> Build[实施]
    Build --> Verify[验证与成果评审]
    Verify --> Accept[用户验收与归档]
    Skill[TaskFlow Skill：阶段引导] -.-> Define
    Skill -.-> Plan
    Skill -.-> Build
    Skill -.-> Verify
    Capabilities[宿主的 Skill、工具、MCP Server 和 Agent] -. Agent 选择并调用 .-> Skill
    Hooks[可选宿主 hooks] -. 提醒、证据与守卫 .-> Skill
    Hooks -. 支持时实施阶段写前门 .-> Define
    Hooks -. 支持时实施阶段写前门 .-> Plan
```

TaskFlow 引导 Agent 在每个阶段考虑有帮助的能力，但不替它选择具体工具。计划审核发生在用户批准之前，与实施完成后的成果评审分开。Hook 仅在宿主支持时辅助执行，各宿主覆盖范围不同；事件映射和限制见 [runtime.md](skills/taskflow/references/runtime.md)。

宿主运行生命周期钩子时，TaskFlow 可在会话启动时提供带采集时间的系统与工作目录快照，并在日期或目录变化后刷新。快照不是实时时钟；状态存储与宿主限制见[运行时说明](skills/taskflow/references/runtime.md#environment-snapshots)。

## 可选的远端 Issue 待办

项目默认使用本地 `TaskFlowDocs/todo.md`。如需把 Issue 用作待办记录，可配置一个或多个 GitHub、GitLab 仓库（包括自托管实例），并选择远程模式。请在项目仓库的 Bash 中运行，并把示例路径改为实际安装的 TaskFlow 目录：

```bash
TASKFLOW_PLUGIN_ROOT="/path/to/installed/TaskFlow"  # replace with the installed plugin path
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" connect work github github.com owner/repo
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" connect lab gitlab git.example.org group/project
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" mode-set remote
bash "$TASKFLOW_PLUGIN_ROOT/hooks/remote-todo" list
```

所选宿主须已安装并登录对应的 `gh` 或 `glab`；项目配置不保存凭据。只有显式操作才会访问远端。`list` 会保留本地条目并提示不完整的来源；在远程默认模式下，仍可用 `bash "$TASKFLOW_PLUGIN_ROOT/hooks/task" intake <goal> --local` 显式创建单条本地待办。

使用 `remote-todo create`、`edit`、`label`、`stage` 和 `promote` 操作选定 Issue。`migrate-to-remote <todo-id> <alias>` 保留原本地条目；`migrate-to-local <alias> <number> --detach` 将内容复制到本地并解除已有关系，不修改远端 Issue。`snapshot <new-file>` 可保存历史元数据：来源顺序、Issue 编号、状态和更新时间；不包含标题、正文或标签。元数据仍可能透露活动情况，也可能过期。来源序号对应导出时的配置顺序；如顺序可能变动，请另行保留当时的顺序。

未提升的本地副本可在核对差异后使用 `reattach-todo <todo-id> <alias> --remote-authoritative` 重新关联原 Issue。本地副本保留，远端 Issue 成为主记录，此操作不修改远端。

已解除关联的活动任务可以用 `reattach-task <task-id>` 重新连接原 Issue；仅当远端阶段与本地一致且 Issue 未关联其他任务时才会连接。请先核对并解决差异；原本地副本和解除关联记录会保留。

迁移前会检查目标仓库全部 Issue 中的稳定 Todo 标记。不要在多个工作区或机器上同时迁移同一条 Todo：检查与创建并非原子操作。在 TaskFlow 外编辑或删除标记会削弱后续去重。

远端写入超时不代表一定失败，重试前须核对操作 ID；`resolve`、`resolve-absent --checked` 和 `ack-update --checked` 用于显式恢复。GitHub 和 GitLab 通常不能保证 Issue 的原子条件更新，并发修改仍可能发生竞态。本地恢复记录必须被 Git 排除，收到提示时运行 `bash "$TASKFLOW_PLUGIN_ROOT/hooks/install-git-hygiene"`。具体命令、隐私和平台限制见[运行时说明](skills/taskflow/references/runtime.md#remote-todo-backend)。
## 仓库文档

`TaskFlowDocs/repository-docs/index.md` 是仓库规则、仓库指引和有范围个人规则的权威路由与检查记录；具体规则内容仍以惯用位置上的源文档为准。

规划或实施非简单任务前，TaskFlow 仅在目录缺失、过期或任务需要未编目的文档类型时刷新目录，然后读取任务阶段适用的文档。目录只记录仓库相对路径，不把仓库自有文档复制或软链接到 `repository-docs/`；该目录只包含 `index.md` 和可选的 `personal.md` 个人规则（每条规则是文件内独立 section）。经明确授权创建缺失文档时，TaskFlow 优先沿用已有惯用文件名，否则对应使用 `README.md`、`CONTRIBUTING.md`、`CODE_STYLE.md` 或 `ROADMAP.md`。发现遗留副本或链接时只报告，未经明确授权不迁移、不删除。

仓库文档优先于个人规则。对于非简单开发，如果缺少 `CONTRIBUTING.md` 或 `CODE_STYLE.md`，TaskFlow 会根据仓库证据起草最小可执行版本；无法从证据判断的政策每次最多按依赖顺序询问三个问题并给出建议，且必须经用户明确批准后才成为约束。`ROADMAP.md` 只有在用户确认产品方向后才起草；其他治理文档仅在当前任务需要时创建。`repository-docs/` 下的个人规则只能增加更严格或正交的个人习惯，不能替代、弱化或冲突于仓库文档；个人规则只存在于本地，不进入 Git，需要共享时改为仓库自有文档。适用文档契约的实质变化遵循与其他任务契约相同的版本门禁。

涉及 fork、远端或 Pull Request 时，TaskFlow 会记录已配置的 remote、目标仓库、base 分支、本地分支关系、远端跟踪信息的新鲜度限制、适用的托管平台规则和提交 PR 前检查。remote 名称不能证明其角色；TaskFlow 不会静默添加或改写 remote、fetch、rebase、merge、push、创建 PR 或声称已同步。

TaskFlow 从不在 base 工作区里写任务文档：每个任务使用独立短生命周期分支与独立工作区，且在工作区的建立是在**第一份任务文档之前**，而不是第一次改动之前。分支规则写在 `CONTRIBUTING.md`，worktree 规则写在 Skill 中。

由于本地任务和已提升的远端任务可能共用 `TaskFlowDocs/todo.md`，TaskFlow 为它内置了 Git 合并驱动，由 `hooks/session-start` 按克隆安装。两个分支各自新增条目、或修改不同条目时无需人工介入；同一条目两侧改法不同仍会保留为真实冲突。Todo ID 由目标内容派生而非递增计数，因此同一基点切出的两个分支不会分到同一个 ID。在托管平台网页端合并 PR 时由服务端执行，不会使用该驱动，这条路径仍退化为普通内容冲突。

创建或更新 Pull Request 前，TaskFlow 必须读取适用的 `.github/pull_request_template.md`，完成每个必填项，在 `plan.md` 中记录字段映射和验证结果；必填项缺失或有歧义时禁止修改 PR。

可以运行 `bash hooks/repository-check [repo-root]` 获取可选的只读检查摘要。它会把缺失的基础治理文档和不明确的分支/远端信息标记为 `needs-user-input`，并列出该 checkout 里未提交的任务产物——未提交的任务目录会跟着你进入下一个 `git checkout` 的分支，于是被下一个任务接手。任务产物这一段不影响退出码，也不会挂到自动 hook 上。`bash hooks/release-check [repo-root]` 是同一类面向发布的报告：比对四个插件 manifest、`CHANGELOG.md` 最新的版本段落、两份 README 的 `claude plugin list` 示例中的版本号，并检查市场目录和标签内的插件版本一致。版本不一致时退出 `2`，manifest 缺失时退出 `3`；CI 在每次改动上都会运行它。

用户对已批准任务提出修正或新增要求时，TaskFlow 必须先分类再修改文档：只改措辞或实现路径的澄清属于工作修订，仅更新受影响记录并在 Plan 变更日志记一行；改动已批准的目标、需求、验收、范围或契约才创建新 Task version 并回到批准门禁。不得带着过期 Plan 继续实施。

## Todo 收件箱

同一个 Git 仓库包含多个项目时，在 Git 根目录的 `.taskflow/projects` 声明项目，每行填写一个相对于仓库根的项目目录。每个声明的项目有自己的 `TaskFlowDocs`。Git 工作树和分支基线仍按仓库管理。已有 `.taskflow-projects` 时，请在开始任务前把声明文件移到新位置。详见[项目归属与迁移规则](skills/taskflow/SKILL.md#project-scope-in-a-git-repository)。

TaskFlow 只自动用于仓库开发需求：功能、Bug 修复、重构、测试、配置/构建/CI 变更。**发布是例外**——它直接在 base 检出上执行 `RELEASE.md`，不创建 Todo 条目、任务目录、分支，也不写 PRD/Plan；它的记录是 `CHANGELOG.md` 段落与 GitHub Release 正文。只读解释、翻译、状态查询、研究、审查和诊断不会创建 Todo 或任务文档；若之后要求实施，再从该实施请求开始进入流程。用户显式调用 `$taskflow` 时，规划或研究也会进入流程。对于适用请求，应先记录到所选 Todo 存储：默认是本地 `TaskFlowDocs/todo.md`，也可显式配置远端 Issue 仓库；条目按 `inbox → clarified → promoted → in_progress → done/cancelled` 演进，提升后创建 `prd.md`、按需创建 `spec.md` 和 `plan.md`，批准后才进入实施。

验证通过后，TaskFlow 将整个任务目录移入 `TaskFlowDocs/achieved/<task-id>/`，同步 Todo 的任务路径和 `done` 状态，并确认活动路径已不存在。已归档任务只读；其 `old/vN/` 历史仅在当前文档或版本摘要需要时才读取。之后若新工作属于该已完成交付物，先将目录取回活动根目录，记录 Todo 来源与重新打开原因，创建新的 Task version，并在修改实现前重新经过批准门禁。

<details>
<summary><strong>为什么不能只依赖 Git？</strong></summary>
<br />

Git 擅长记录机械修改；TaskFlow 增加的是**语义历史**：只有目标、范围、验收、架构、接口/数据契约、兼容性或风险决策发生变化，才创建新的 Task version（措辞与实现路径澄清为工作修订，不走版本通道）。这样保存的是“上一版设计意味着什么”，而不只是“哪些行变了”。

</details>

## 无侵入 Agent

| TaskFlow 提供 | TaskFlow 不会做 |
| --- | --- |
| 澄清 → 批准 → 实施 → 验证 → 归档的共同协议 | 当 Agent 或任务管理器本身；代理、守护进程或 API 网关 |
| 项目内 Markdown 任务事实 | 把状态藏在托管数据库或专有 UI |
| 状态、批准、交接、回滚和恢复记录 | 替换编辑器、Git、测试工具或其他 Skills |
| 重大决策的语义版本边界 | 强制 Agent 模型、编程语言、框架或工具链 |

起草 PRD、Spec、Plan 或 Test 前，Agent 先核对实际可用的候选，有适合当前产物的就使用。可观察调用先用 `hooks/capability-context stage` 登记选中的能力，实际调用无法观察时用 `hooks/task declared`。选择 Unaided 时，用 `hooks/task unaided` 记录查了哪里，以及没有候选或逐项排除的理由。请求批准前，用 `hooks/task contribution <stage>` 检查实际贡献和当前产物的位置。待批准的阶段登记可用 `hooks/task correct-stage` 更正，再选择能力或登记 Unaided。Test 使用 `hooks/capability-context release-test`。各宿主和 shell 路径的覆盖范围见 [runtime.md](skills/taskflow/references/runtime.md)。

TaskFlow 还可与宿主 Hook 协作，做有限的记账和会话恢复提示。各宿主覆盖不同：Gemini 和 Copilot 的文件写前门已有夹具测试，但真实会话覆盖尚未核实。实际能力调用无法观察时使用 `hooks/task declared`。Hook 不创建、改写或删除核心任务文档，也不代为批准；没有 Hook 的宿主仍执行相同流程。各事件和限制见 [runtime.md](skills/taskflow/references/runtime.md)。

## 防止设计丢失的一条规则

```text
普通修改：保持当前 vN

重大决策变化：归档 vN → 创建 vN+1 → 回到 ready → 重新批准
```

| 属于工作修订 | 会创建 Task version |
| --- | --- |
| 措辞、批准设计内的实现路径澄清、错别字、进度、测试结果 | 目标、需求、验收、范围、架构/接口/数据契约、兼容性、风险、标准 |
| 更新当前文件 + Plan 变更日志记一行 | 先把旧版本存进 `old/vN/`，再更新当前文件 |
| Git 显示这次编辑 | Git 与 TaskFlow 共同解释这次决策 |

### 一个具体的恢复示例

```diff
  TaskFlowDocs/2026-09-05-billing-export/
  ├── prd.md                       # 当前 v2：新增 CSV 导出
  ├── spec.md                      # 当前 v2 设计
  ├── plan.md                      # v2 批准与验证
+ └── old/v1/
+     ├── version.md               # v1 为什么被替代
+     └── snapshot/                # v1 恢复点
```

需求中途变化时，TaskFlow 不会覆盖唯一的设计文件，而是保留 v1、记录 v2 的变化原因，并要求重新批准后继续实施。

## 生命周期

```mermaid
stateDiagram-v2
    [*] --> planning
    planning --> ready: PRD / Spec / Plan 完成
    ready --> in_progress: 显式批准
    in_progress --> checking: 实现完成
    checking --> completed: 验收通过
    planning --> blocked
    in_progress --> blocked
    blocked --> planning: 条件解除
    in_progress --> ready: 重大变化 / 新版本
    completed --> [*]
```

| 状态 | 含义 |
| --- | --- |
| `planning` | 澄清需求、证据和设计 |
| `ready` | 文档完成，等待批准 |
| `in_progress` | 按批准后的计划实施 |
| `checking` | 运行验收与质量检查 |
| `completed` | 验证通过，作为只读历史归档 |
| `blocked` | 记录具体阻塞和所需输入 |

> [!WARNING]
> `ready` 不等于批准。批准必须写入 `plan.md`，然后才能进入 `in_progress`。

## 快速开始

TaskFlow 支持 Claude Code、Codex、CodeBuddy、dsh、Trae、Gemini CLI 和 GitHub Copilot CLI。不同宿主的打包和事件覆盖不同，详见安装说明与 [运行时参考](skills/taskflow/references/runtime.md)。

## 安装指定版本

### Gemini CLI

先检出所需发布标签，再构建 Gemini 独立扩展包。目标目录必须不存在；如需让 Gemini 从本地来源更新，请保留它。
以下命令适用于包含 `tools/build-gemini` 的版本；较早版本请按照对应标签中的 README 操作。

```bash
git clone --branch <release-tag> https://github.com/hkwuks/TaskFlow.git taskflow-src
bash taskflow-src/tools/build-gemini taskflow-gemini
gemini extensions install ./taskflow-gemini
```

### GitHub Copilot CLI

添加 TaskFlow 自有插件市场后安装，无须单独克隆仓库：

```bash
copilot plugin marketplace add 'hkwuks/TaskFlow#<release-tag>'
copilot plugin install taskflow@taskflow
```

这是 TaskFlow 自有市场，不是内置的 `awesome-copilot` 目录。官方或社区目录的收录取决于各自的发现或审核流程；上面的命令不代表已经收录。

CodeBuddy 与 WorkBuddy Enterprise 的官方文档使用相同的 `codebuddy-plugins-official` 市场和兼容的插件清单。TaskFlow 是否已被该官方市场收录，以及其在真实 WorkBuddy 会话中的行为，尚未验证。

Gemini 可观察的 `write_file` 和 `replace` 调用接入写前门；其他写入需要显式执行 TaskFlow 工作树预检。Copilot CLI 不注入命令式提示 Hook 的输出，须直接遵循 TaskFlow Skill 的登记指引。Copilot 云端任务默认没有安装插件。这两种接入仍需真实宿主验收，夹具通过不代表宿主已成功加载。

一个发布标签同时确定 TaskFlow 的市场目录和对应版本的插件，不需要第二个标签。

Claude Code 或 Codex 已注册 `taskflow` 市场时，切换到指定版本前，先在对应宿主运行 `claude plugin marketplace remove taskflow` 或 `codex plugin marketplace remove taskflow`，再添加指定版本的市场并重新安装插件。Claude Code 市场来源由管理员管理时，需更新对应设置。

```bash
claude plugin marketplace add 'https://github.com/hkwuks/TaskFlow.git#v1.3.14'
claude plugin install taskflow@taskflow
codex plugin marketplace add hkwuks/TaskFlow --ref v1.3.14
codex plugin add taskflow@taskflow
```

CodeBuddy、dsh 和 Trae 可以通过检出指定标签选择版本：

```bash
git clone --branch v1.3.14 https://github.com/hkwuks/TaskFlow.git taskflow-v1.3.14
codebuddy plugin marketplace add ./taskflow-v1.3.14
codebuddy plugin install taskflow@taskflow
package="$(npm pack --ignore-scripts ./taskflow-v1.3.14)"
dsh plugin --profile web add "./$package"
```

Trae 从这个检出目录复制下文列出的文件。如果 hook 配置引用了该目录，请保留它。

### 用 Claude Code 安装

先添加 TaskFlow 市场，再安装插件：

```bash
claude plugin marketplace add hkwuks/TaskFlow
claude plugin install taskflow@taskflow
```

`main` 上的市场目录指向最新稳定版的 Git 标签。刷新市场即可发现该发布版本。

> [!TIP]
> 会话内同样两步：`/plugin marketplace add hkwuks/TaskFlow` 然后 `/plugin install taskflow@taskflow`。

验证是否加载成功：

```bash
claude plugin list
#   taskflow@taskflow    Version: 1.3.14    Status: ✔ enabled
```

更新已有安装：

```bash
claude plugin marketplace update taskflow
claude plugin update taskflow@taskflow
claude plugin list
```

### 用 Codex CLI 安装

添加同一个市场，再安装插件：

```bash
codex plugin marketplace add hkwuks/TaskFlow
codex plugin add taskflow@taskflow
```

Codex 与 Claude Code 使用同一个稳定版条目。Git 标签确定市场安装的插件版本。

依赖这些 hook 之前，先在 Codex 的 `/hooks` 里复核并信任该插件的 hook：Codex 只运行用户已复核并信任的 hook，未复核的安装会显示为 enabled 而 hook 实际不生效。TaskFlow 在 Codex 上接入 SessionStart、每轮提醒、`PreToolUse`（匹配 `apply_patch`）的写前门，以及 `PostToolUse` 的外部查证记录。写前门从补丁文本里解析目标路径，因为 Codex 的编辑工具不提供文件路径（已文档化，尚未在真实 Codex 上实测，见 runtime 参考的 **Codex specifics**）。Codex 的调用身份字段尚未经真实会话验证；实际调用不可观察时使用 `hooks/task declared`，无合适能力时使用 `hooks/task unaided`。

验证是否加载成功：

```bash
codex plugin list
#   taskflow@taskflow    installed, enabled
```

更新已有安装：

```bash
codex plugin marketplace upgrade
codex plugin add taskflow@taskflow
codex plugin list
```

### 用 CodeBuddy 安装

添加同一套市场，然后安装插件。这些是 **CodeBuddy Code CLI** 命令——CodeBuddy IDE 客户端并不实现它们：

```bash
codebuddy plugin marketplace add hkwuks/TaskFlow
codebuddy plugin install taskflow@taskflow
```

CodeBuddy 读取 `.codebuddy-plugin/marketplace.json` 这份目录，其中带有与其它宿主一致的固定版本条目。manifest 接入 SessionStart hook，以及写前能力门和它的记录钩子，通过 CodeBuddy 自家插件使用的 `CODEBUDDY_PLUGIN_ROOT` 变量。

依赖这些 hook 之前，先在 CodeBuddy 的 `/hooks` 面板里确认它们：该面板是宿主的权威入口，未经确认的 hook 不会生效。

确认已加载：

```bash
codebuddy plugin list
#   > taskflow@taskflow
#     Version: 1.3.14
#     Scope: user
#     Status: enabled
```

更新已有安装：

```bash
codebuddy plugin marketplace update taskflow
codebuddy plugin install taskflow@taskflow
codebuddy plugin list
```

CodeBuddy 通过 `/reload-plugins` 重新加载 hooks、技能和代理，无需重启。

### 用 dsh 安装

TaskFlow 仓库的根目录就是 dsh 插件包。先将所需版本的检出目录打包，确保 dsh 安装其声明的依赖：

```bash
package="$(npm pack --ignore-scripts <仓库根目录>)"
dsh plugin --profile web add "./$package"
```

`npm pack --ignore-scripts` 不运行包脚本。直接添加本地检出目录可能只建立链接，导致 Hook 桥接依赖无法解析。
如果 pnpm 提示 TaskFlow 的 Agent Skill 等待批准，请先在 dsh profile 目录运行 `pnpm approve` 审核，否则不要假定该 Skill 已可用。

该包声明了 `dsh.bundle.patch`，所以 `dsh` 会自行把它追加到 profile 的
`dsh.profile.bundles`——不需要手写任何 profile YAML。启动该 profile 即可挂载
TaskFlow 的技能与 SessionStart hook。

dsh 通过 `hooks/hooks-dsh.json` 和 dsh 自带的 Claude Code hook 桥接，运行与其它宿主
同一个 `hooks/session-start` 脚本。桥接的两个特性决定了这份配置的形态，两者都能在该
文件中看到：hook 走 dsh 的拦截点而不是插件 manifest，命令串带有 `CLAUDE_PLUGIN_ROOT`
前缀则是因为桥接只在该字符串内替换这个变量、并不导出它，而 `session-start` 依据环境
变量选择输出格式。

dsh 的 SessionStart 来源是 `startup`、`resume`、`clear`、`compact`，没有 `fork`，
因此 dsh 的 matcher 不含它。

升级时，打包新版本标签并将得到的归档添加到 profile。

### 用 Trae 安装

以下通过项目级文件配置 Trae IDE。Trae CLI 有自己的插件市场，但 TaskFlow 通过该 CLI
安装及运行 Hook 尚未验证。TaskFlow 提供 Trae IDE 自有格式的 `hooks.json`：

```bash
# 在你的项目里执行，<taskflow> 是 TaskFlow 检出目录
mkdir -p .trae/skills
cp -r <taskflow>/skills/taskflow .trae/skills/taskflow
sed 's#<TASKFLOW_ROOT>#<taskflow>#g' <taskflow>/hooks/hooks-trae.json > .trae/hooks.json
```

`<taskflow>` 请用绝对路径：Trae 不会替换 hook 命令里的任何占位符，写进
`.trae/hooks.json` 的路径必须已经是解析好的。Windows 上要为 PowerShell 改写这四条命令：
`bash '<路径>' <脚本>` 变成 `& '<路径>\hooks\run-hook.cmd' <脚本>`，而
`CLAUDE_PLUGIN_ROOT='<路径>'` 前缀变成放在它前面的 `$env:CLAUDE_PLUGIN_ROOT='<路径>';`。
该启动器会自行定位 Git for Windows 的 Bash（找不到时会非零退出并说明原因）。技能是拷贝
快照：TaskFlow 升级后需要重跑一次 `cp`。

Trae 会得到与其它宿主相同的 `hooks/session-start` 摘要，并通过 Trae 的
`PreToolUse`/`PostToolUse` 接入同一个写前能力门。`hooks/hooks-trae.json` 在
SessionStart 命令上自行设置 `CLAUDE_PLUGIN_ROOT`，因为 Trae 不注入任何插件根变量，而
正是这个变量让 `session-start` 输出 Trae 能读取的嵌套上下文字段。
如果在 Trae 中打开 **设置 → Hooks → 导入 CLAUDE 中的 Hooks 配置**，Trae 也会读取
Claude Code 的 hook 配置，把 `~/.claude/settings.json` 与项目里的 `.claude/settings.json`
同 `.trae/hooks.json` 合并执行。本仓库记录的是上面这条安装路径。

> Trae 支持依据的是 `docs.trae.cn`（阅读于 2026-10-09），未在真实宿主上实测；第一次在
> Trae 上跑就是确认或修正它的时候。

### 想用本地副本？

开发或检查源码时，可以把市场指向本地检出目录而不是 GitHub。这样会有意绕过远程稳定版固定点，插件和 hooks 改为使用你控制的本地文件：

```bash
# Claude Code
claude plugin marketplace add <仓库根目录>
claude plugin install taskflow@taskflow

# Codex CLI
codex plugin marketplace add <仓库根目录>
codex plugin add taskflow@taskflow

# CodeBuddy
codebuddy plugin marketplace add <仓库根目录>
codebuddy plugin install taskflow@taskflow

# dsh（安装从所需检出版本构建的包）
package="$(npm pack --ignore-scripts <仓库根目录>)"
dsh plugin --profile web add "./$package"
```

安装后告诉你的 Agent：

```text
使用 $taskflow 规划、执行、验证并归档这个任务。
```

然后把想法记录到所选本地 Todo 或远端 Issue 仓库；澄清后的条目再提升为 `prd.md`、按需的 `spec.md` 和 `plan.md`；审阅任务文档并记录批准，再按每个步骤的 checklist 实施和记录验证结果。

> [!TIP]
> 边界清晰的简单单文件修改可以直接完成并做最小验证，不必为了流程创建空文档。

> [!NOTE]
> Hooks 是可选的。插件安装的 SessionStart hook 注入一份简短的状态摘要（未完成的收件箱条目 + 活跃任务）和当前阶段适用的仓库文档路由，让 Agent 不必重读整棵树。它从不创建、改写或删除 `prd.md`/`spec.md`/`plan.md`/`reference/index.md`，也从不批准；它唯一会写的文件是所选任务的 `sessions.md` 会话索引和 `TaskFlowDocs/repository-docs/index.md` 里确定性的路由元数据。没有 hooks 的宿主按同样的流程运行。

对于机械性的生命周期更新，Agent 可以显式运行 `hooks/run-hook.cmd task intake|promote|unpromote|state|progress|unaided|complete`；这些写命令不会绑定到事件 Hook。

## 验证与 CI

每条检查都是仓库根目录下的普通脚本——不需要服务、不需要测试框架，除工具自身外不需要语言运行时：

| 命令 | 检查什么 |
| --- | --- |
| `bash hooks/smoke-test` | 构造临时 `TaskFlowDocs` 夹具，通过 hook 跑完整生命周期。`hooks/smoke-test-windows.ps1` 是 Windows 上的等价实现（PowerShell 5.1 + `run-hook.cmd`）。 |
| `bash hooks/repository-check .` | 只读的仓库就绪度检查：缺失的基础治理文档、不明确的分支/远端信息，标记为 `needs-user-input`。 |
| `bash hooks/release-check .` | 一次发布要改动的所有版本字面量是否一致，以及两份市场目录是否选择同版标签的插件。不一致退出 `2`，manifest 缺失退出 `3`。 |
| `python3 evals/runner.py` | 针对不可变示例任务树的离线路由评测。runner 属于仓库工具链，是这里唯一需要 Python 的东西。 |

`.github/workflows/hooks.yml` 在每次推送 `main` 和每个 Pull Request 上跑四个作业：`smoke`（Ubuntu / macOS / Windows 矩阵）、`release`、`todo-merge-audit`（推送范围内没有 merge 丢掉 Todo 条目）、`evals`。smoke 作业刻意不安装任何语言运行时——hook 本身不依赖运行时，所以一旦某个 hook 长出解释器依赖，会在这里失败，而不是等到用户会话里才暴露。

`CONTRIBUTING.md` 把 CI 立为测试权威：上面的工作流在每个 Pull Request 和每次推送 `main` 时，于三台宿主上跑 smoke 套件；留给本地的是 CI 跑不到的检查——Skill 校验器与 `git diff --check`。`RELEASE.md` 是发布清单：一次发布要挪动的版本字面量、发布标签与其 catalog pin 必须遵守的两提交顺序，以及回退规则。它在 base 检出上执行，而不是作为一个 TaskFlow 任务。

hook 本身的说明在 [`hooks/README.md`](hooks/README.md)——每个 hook 允许写什么、为什么是 extensionless bash 且不依赖语言运行时，以及各宿主的接线方式。

## 与相邻工具的比较

TaskFlow 不试图替代 SDD、角色化多 Agent 方法或项目管理工具，它覆盖的是一个更具体的层：**仓库内持久化的任务事实、状态边界和可恢复决策历史。**

| | TaskFlow | [Spec Kit](https://github.com/github/spec-kit) | [OpenSpec](https://github.com/Fission-AI/OpenSpec) | [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Issue / 项目管理工具 |
| --- | --- | --- | --- | --- | --- |
| **主要关注** | 任务状态与语义历史 | 规范驱动开发流程 | 可配置的规范/变更流程 | 角色化 Agent 方法论 | 负责人和任务协调 |
| **核心单元** | 本地 TaskFlowDocs 目录 | Spec 与工作流产物 | Spec 与 change 产物 | Agent、角色与工作流 | Ticket、Card、Issue |
| **设计恢复** | 明确的 `old/vN/` 归档 | 取决于仓库和采用的流程 | 取决于项目配置与 Git 实践 | 取决于所选流程和仓库历史 | 通常只有活动记录 |
| **Agent 交互** | Skill 指令 + 有边界的宿主 hook 协作（Claude Code、Codex、CodeBuddy、dsh、Trae） | 工具/工作流约定 | 可配置工作流约定 | 角色与编排模式 | 通常在 Agent 上下文之外 |
| **基础设施** | Markdown + 文件系统 + Git | 仓库文件与配套工具 | 仓库文件与配套工具 | 方法论资产与配套工具 | 通常是托管服务 |
| **如何组合** | — | 用于生成规范，再将审阅后的事实放入任务目录 | 将审阅后的 Spec/change 放入任务目录 | 将角色产出作为参考/任务产物保存 | 将 Ticket 链接到任务目录 |

### 如何选择

<table>
<tr><td><strong>选择 TaskFlow</strong></td><td>你经常丢失任务上下文、覆盖已有设计，或者跨会话、跨 Agent 难以恢复工作。</td></tr>
<tr><td><strong>选择 Spec Kit / OpenSpec</strong></td><td>你主要需要一套完整或可配置的规范驱动开发流程。</td></tr>
<tr><td><strong>选择 BMAD-METHOD</strong></td><td>你需要角色化的多 Agent 交付方法论。</td></tr>
<tr><td><strong>选择 Issue Tracker</strong></td><td>你需要优先级、负责人、期限和报表。</td></tr>
<tr><td><strong>组合使用</strong></td><td>用外部工具协调工作，用 TaskFlow 保存那些让工作可恢复的决策。</td></tr>
</table>

> [!NOTE]
> 这是定位比较，不是基准测试或功能数量排名。采纳前请核对各项目当前文档与兼容性。

## 护栏，而非官僚流程

| 原则 | 落地方式 |
| --- | --- |
| **一个任务，一个事实来源** | 活跃任务的事实只放在一个任务目录里。 |
| **最轻量的可用产物** | 小而自包含的任务省略 `spec.md`。 |
| **先归档，再替换** | 重大更新前先保存旧的逻辑版本。 |
| **批准必须显式** | `ready` 绝不会悄悄变成 `in_progress`。 |
| **验证是一个事实** | 在 `plan.md` 里记录检查了什么、结果如何。 |
| **工具保持可选** | 其他 Skill 可以贡献内容；经审阅的任务产物仍是权威。 |

## 仓库结构

```text
skills/taskflow/                     # 工作流本体
├── SKILL.md                         # 工作流入口
├── agents/openai.yaml               # Agent 元数据与默认提示词
└── references/
    ├── artifacts.md                 # 文档模板与输出路由
    ├── runtime.md                   # hook 规则与宿主事件映射
    └── versioning-and-recovery.md   # 版本切换与安全恢复规则

hooks/                               # 可选的宿主/工具链 hook —— 见 hooks/README.md
├── session-start                    # SessionStart 入口
├── capability-gate                  # 阶段文档的写前门
├── capability-evidence              # 记录真实的能力调用
├── session-record                   # 把宿主会话 id 写进 sessions.md
├── summarize-state                  # 派生状态摘要（共享逻辑）
├── repository-docs-context          # 同步 index 元数据并派生路由
├── install-git-hygiene              # 仓库本地的 Git 配置：Todo 合并驱动 + 本地文件排除
├── merge-todo                       # 驱动本体：按条目合并 todo.md
├── task / archive / version / reopen # 显式生命周期命令
├── task-id                          # 任务名的唯一合法规则
├── release-check / todo-check       # 发布版本字面量；被丢掉的 Todo 条目
├── hooks{,-codex,-codebuddy,-dsh,-trae}.json   # 每个宿主一份接线文件
└── run-hook.cmd                     # 跨平台启动器

evals/                               # 离线路由评测（runner.py + cases/、fixtures/）
tools/fixture-compare                # 逐字节比对两次 smoke-test 的夹具
tools/workflow-affected              # 改动路径能影响哪些 CI job
.claude-plugin/ .codex-plugin/ .codebuddy-plugin/   # 各宿主清单与目录
.github/workflows/hooks.yml          # CI：smoke 矩阵、release、todo 审计、evals
```

## 许可证

[AGPL-3.0](LICENSE)
