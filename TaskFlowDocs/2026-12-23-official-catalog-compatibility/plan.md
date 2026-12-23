# Plan — Prepare official plugin catalog compatibility and clarify installation for all s
> Task version: v1
> Status: in_progress

## Spec Pointers

- `spec.md`

## Reference Pointers

## Related Tasks

- TF-20261009-99045e 涉及统一宿主安装说明；本任务涉及官方目录兼容及安装说明交集，不自动合并或关闭该待办。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development`：梳理需求范围。
- [Spec] Declared `agent-skills:spec-driven-development`：定义验收、错误与边界。
- [Plan] Declared `agent-skills:planning-and-task-breakdown`：拆分打包、文档和收录阶段。
- [Test] Declared `agent-skills:test-driven-development`：确定失败用例及宿主回归边界。

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#In Scope | 将用户目标拆为受支持宿主、WorkBuddy 验证及不包含的 Codex 精简版。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Validation and Error Semantics | 明确产物版本、平台 Hook 和市场状态错误的处理。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — Gemini 打包与发布 | 将 Gemini 打包拆出独立步骤并列出依赖、验收和回退。
- [Test] `agent-skills:test-driven-development` | spec.md#Code and Test Constraints | 指定先写失败用例并覆盖包布局、版本和七宿主回归。

## Preconditions

- 用户指定 Gemini、Copilot、Claude Code、CodeBuddy、dsh 为首批收录目标；Codex 精简版不在本期范围。具体计划完成后按仓库规则取得批准。
- 五个原有宿主以及 Gemini、Copilot 的安装和 Hook 回归均需覆盖。

## Plan Review

- Verdict: sound
- 说明：Gemini 画廊发现与实际宿主验收仍须在执行中验证，失败时停止声明收录。
- Coverage: 五个目标目录、WorkBuddy 和七个既有宿主；Codex 公共目录精简版不在本期。
- Verifiability: 每步有实际产物、测试、目录记录和失败处理；外部审核不冒充本地完成。
- Layer ownership: 插件打包、宿主配置及仓库文档；不修改提供给其他仓库的默认规则。

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 2 | 核对插件清单及 Hook，运行宿主回归和可用的真实安装。
- host-coverage/codex: Step 2 | 核对现有配置不变并运行宿主回归。
- host-coverage/codebuddy: Step 2 | 验证清单、官方目录条件和加载；WorkBuddy 单独验收。
- host-coverage/dsh: Step 2 | 验证 bundle、目录资料和宿主加载。
- host-coverage/trae: Step 2 | 核对既有安装与配置不变并运行宿主回归。
- host-coverage/gemini: Step 1 | 三平台验证打包、Hook、安装和版本。
- host-coverage/copilot: Step 2 | 验证市场清单、Hook、版本及 CLI 安装。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-23 12:06 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: 0ac16e48a234c80300e5b49d04fb9376c5154879

## Steps

### Step 1 — Gemini 打包与发布

- Goal: 以同一版本标签生成符合官方命名和根布局的 Windows、Linux、macOS 扩展附件，保留 Claude 的现有 Hook。
- Dependencies: 官方附件安装与画廊发现行为验证；不使用未经验证的自动收录假设。
- Files: `tools/build-gemini`、`hooks/test-gemini-package`、发布流程及其测试。
- Implementation checklist:
  - [ ] 确定产物与当前发布脚本的对接点，实现可重复的平台打包和版本一致性检查。
  - [ ] 检查附件根清单和平台 Hook；真实 Gemini 环境可用时执行安装、会话及写入门控。
- Acceptance: 三平台配置各自正确；不覆盖其他宿主配置；画廊未验证时不得声称已收录。
- Verification: 三平台 CI 和可用真实宿主的安装日志。
- Rollback: 回退产物生成变更，不删除现有标签或插件。
- Status: in_progress

### Step 2 — 其他目录与双语安装文档

- Goal: 核对 Copilot、Claude、CodeBuddy、dsh 清单与提交规则，按需补足元数据；拆分中英文安装说明。
- Dependencies: Step 1 的发布方案及现有清单。
- Files: 各宿主清单、`README.md`、`README.zh-CN.md`、相应验证脚本。
- Implementation checklist:
  - [ ] 验证官方或社区要求，准备提交所需 URL、版本、许可证和审查材料。
  - [ ] 区分自建目录与官方目录，清楚说明版本固定与功能限制。
- Acceptance: 现有七宿主入口保持可用；WorkBuddy 的共享市场与清单规则列为独立验收。
- Verification: 七宿主配置和受影响的安装测试；可用时实际加载 Copilot、Claude、CodeBuddy、dsh、WorkBuddy。
- Rollback: 撤回对应清单和文档变更。
- Status: in_progress

### Step 3 — 收录准备与验收

- Goal: 准备 Gemini 主题、Copilot 申请、Claude 提交、CodeBuddy PR 和 dsh 社区 PR；区分账户操作、外部审核与本地验证。
- Dependencies: Steps 1–2 通过且收录目标所需版本已发布。
- Files: 当前任务的验证记录与外部提交材料。
- Implementation checklist:
  - [ ] 核对已发布版本和标签对应提交；需要身份或账户时向用户说明具体步骤。
  - [ ] 记录每个目录的申请与审核结果，不把提交当作收录成功。
- Acceptance: 本地可准备材料完成；外部审核或用户操作未完成则明确保留待办。
- Verification: 目录页面、审核记录、真实安装结果各自独立记录。
- Rollback: 停止提交或按平台规则撤回，保留现有发布。
- Status: in_progress

## Checkpoints

## Verification / Review

- 根据用户要求将 Gemini 构建脚本移至 `tools/`，宿主清单和 Hook 配置保留在 `gemini/`；以包含盘符、中文和空格的 Windows 绝对路径运行打包回归通过，并核对发布检查与 CI 路径分类。

- PR #181 首轮 Windows smoke 失败：GNU tar 将盘符路径中的冒号解析为远程主机。本机以含盘符、空格和中文的路径复现；改用在包目录内读取相对路径后，同一 Gemini 打包用例通过。等待新一轮 CI。

- 2026-12-23：Windows 上在项目内隔离用户目录运行 Gemini CLI 0.74.1，生成的包通过 `extensions validate`、本地 `extensions install` 和 `extensions list`；核对安装后的 Windows Hook 配置与源码一致，Skill 可见。未测试真实模型会话、写入拦截或 GitHub Release 安装。安装缓存和用户配置已清理。
- 2026-12-23：发布测试切片通过版本漂移、清单、标签和 `release-version` 回归；修复 dsh 安装示例增加一行后测试仍截取五行的问题。全量 smoke 因耗时中止，不计为通过。

- Gemini manifest now exists under gemini/ and is copied into each release archive. Local fixture verified three-platform packaging, release-version 1.3.12 to 1.3.13, drift rejection, and CI path classification. Gallery recognition and Git fallback remain unverified.


- Gemini ???????????? gemini/?Windows Git Bash ????????????????????????????????????????


- 2026-12-23 Step 3: Submission material prepared; release, external review and Gemini gallery discovery pending

- 2026-12-23 Step 2: Host fixtures and official CLI manifest checks passed; real hooks and directory listing remain

- Windows Git Bash：`hooks/test-gemini-package .gemini-package-test5` 通过，检查三平台 Hook 配置、清单版本与附件根路径；该测试为夹具，非 Gemini 真人宿主验收。
- `hooks/release-check .` 通过；`git diff --check` 通过。
- 本机 `copilot --version` 报告仅有 VS Code 安装引导，无法作为 Copilot CLI 验收。Gemini、CodeBuddy、dsh 和 WorkBuddy 真机验收待核实可用环境。
- Gemini 官方文档一方面提及归档根清单，另一方面说明画廊通过 GitHub 代码搜索发现清单；只生成发布附件是否足够仍待验证，不能认定已满足自动收录。
- 根 Hook 复核：共享的是底层脚本，不是各宿主配置完全相同。Gemini CLI 0.74.1 混合配置安装成功但启动时 PowerShell 报错；Claude Code 2.1.311 忽略未知 `BeforeAgent`。不能通过直接合并接线文件解决。
- Superpowers v7.1.0（提交 `522986dabe61efd8bee711a6ffe30df679cf6195`）实机对照：Gemini CLI 0.74.1 隔离安装成功并列出 `GEMINI.md`；保留原 SessionStart matcher 的探针未触发，去掉 matcher 的探针和 BeforeAgent 探针触发。CLI `matchesTrigger` 为字符串相等；这不证明其他 Gemini 版本或交互模式行为。
- context-mode 对照：根目录 Hook 归 Gemini，Claude 市场指向自包含子目录。Claude Code 2.1.311 隔离样例中，子目录作为市场条目可实际安装，缓存包含 Claude Hook 和 Skill；清单跨 `../../skills` 引用会被验证器拒绝。Ponytail v5.4.0 不提供根 `hooks/hooks.json`，Gemini 通过 `AGENTS.md` 获得指令。
- Gemini CLI 0.74.1：隔离配置下 `extensions validate` 通过，真实 `extensions install` 后 `extensions list` 显示 TaskFlow 1.3.12 和 Skill；尚未执行真实对话与 Hook。
- Copilot CLI 1.0.129：`--plugin-dir . plugin list --json` 显示启用的 taskflow；尚未验证真实会话 Hook。
- Claude Code 2.1.311：插件清单 `plugin validate ... --profile directory --json` 通过；缺图标为非阻断警告。
- CodeBuddy CLI 2.191.5：插件与市场清单验证通过，市场清单缺版本是非阻断警告。
- DSH 0.3.0-rc.4：本地目录链接安装后启动报告桥接模块缺失；同一工作树经 `npm pack --ignore-scripts` 打包后，隔离 profile 安装并启动，无插件激活错误。尚未验证真实任务事件。
- pnpm 测试提示使用了用户目录下的全局 pnpm store，虽然设置了项目内缓存变量仍有一个包下载到该 store；未删除或更改既有 store，后续测试须先核实 pnpm store 参数。
- `hooks/test-host-parity` 七宿主事件夹具通过。WorkBuddy 客户端未实测。

- 2026-12-23 Step 1: Windows fixture passed; gallery and real hosts pending

## Change Log

- 用户取消 Claude 官方目录投稿；Claude Code 现有插件兼容和验证仍在范围内。CodeBuddy 投稿继续，用户愿意配合登录 CNB。

## Follow-ups

- dsh 社区目录投稿：[PR #25837](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/25837) 已提交并通过自动检查，等待维护者审核；投稿条目以该 PR 为准。
- Gemini：仓库已添加 `gemini-cli-extension` topic；发布后仍需核实 Release 包安装、Git 回退和画廊发现。
- Copilot：通过 [external plugin issue 表单](https://github.com/github/awesome-copilot/issues/new?template=external-plugin.yml) 投稿；需使用包含本任务改动的正式版本、标签及对应提交，并先核对公开仓库、不可变引用与重复条目。
- CodeBuddy / WorkBuddy：官方市场投稿及 WorkBuddy 客户端验证仍未完成。Claude 官方目录投稿已取消，保留 Claude Code 兼容性。

## Version History

- v1 — planning.
