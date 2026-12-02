# Plan — 按标签安装同版本 TaskFlow
> Task version: v1
> Status: completed

## Spec Pointers

- `spec.md`

## Reference Pointers

- `RELEASE.md`、`hooks/release-check`、两个已跟踪的市场目录。
- Claude Code 和 Codex CLI 的官方安装命令说明。

## Related Tasks

- TF-20261201-0314e6。

## Skills / Tools Used

- [PRD] Declared `agent-skills:spec-driven-development` — 核对发行目标和固定版本安装的范围。
- [Spec] Declared `agent-skills:spec-driven-development` — 定义标签、目录和载荷之间的契约。
- [Plan] Declared `agent-skills:planning-and-task-breakdown` — 将 Git 规则、可复现验证和安装命令按依赖排列。
- [Test] Unaided — none applied; considered: testing strategy.

## Capability Contributions

- [PRD] `agent-skills:spec-driven-development` | prd.md#Acceptance Criteria | 把选定版本与实际安装版本一致变成可在隔离环境读回的验收。
- [Spec] `agent-skills:spec-driven-development` | spec.md#Interfaces, Data Flow, and Contracts | 将目录和载荷定位为同一标签快照，并明确由发布检查校验的接口。
- [Plan] `agent-skills:planning-and-task-breakdown` | plan.md#Step 1 — 验证标签对应的市场目录 | 把 Git 和目录校验放在先行步骤，之后用宿主安装复核可用性。

## Preconditions

- 用户批准 v1。如后续需要真实发布，按 RELEASE.md 单独授权。

- 分别记录 Claude Code、Codex、CodeBuddy、dsh 和 Trae 的固定安装路径、支持依据、验证证据与未覆盖项。

## Plan Review

- Verdict: sound
- Coverage: 单标签下的目录和插件、发布检查、唯一性及五宿主安装路径均有对应步骤。
- Verifiability: 临时 Git 树覆盖正确标签、过旧目录、冗余字段、同名分支和版本不符。分开记录宿主真实安装与静态检查。
- Layer ownership: 校验器验证提交图和目录数据。发行指南定义推送顺序。各宿主负责安装。

## Approval

- Status: approved
- Approved by: user
- Approved at: 2026-12-02 16:28 +0800
- Approved version: v1
- Approved scope: PRD / Spec / Plan
- Approved repository checks: f65def3b4d42e49fb3ea4faba53f72498dfc1edd

## Repository Rule Checks

- host-coverage: applies
- host-coverage/claude-code: Step 2 | 隔离用户目录安装公开标签，读回安装版本。
- host-coverage/codex: Step 2 | 隔离用户目录以 --ref 安装公开标签，读回安装版本。
- host-coverage/codebuddy: Step 2 | 核对官方市场格式、独立目录与当前可用安装入口。
- host-coverage/dsh: Step 2 | 验证按版本选取 Git 发布内容及其 dsh bundle 版本。
- host-coverage/trae: Step 2 | 验证从标签 checkout 选择要复制的 hook 和 Skill 文件。

## Steps

### Step 1 — 验证标签对应的市场目录

- Goal: 在发布前能确定公共标签对应正确的两份目录和载荷。
- Dependencies: 用户批准 v1。
- Files: hooks/release-version、hooks/release-check 及其 Git 夹具。
- Implementation checklist:
  - [x] 从 X.Y.Z 统一生成两份目录的版本 ref。
  - [x] 验证公共标签与同版清单和目录，拒绝同名分支、过时目录和冗余 SHA。
  - [x] 旧版已发布目录与常规开发检查仍可核对。
- Acceptance: 正常和拒绝样例可本地复现。
- Verification: 临时 Git 仓库及既有发布检查。
- Rollback: 回退指定标签的检查模式与回归。
- Status: done

### Step 2 — 接入发布与版本安装说明

- Goal: 发布步骤和两个宿主的使用说明都基于公共安装标签。
- Dependencies: Step 1。
- Files: RELEASE.md、README.md、README.zh-CN.md。
- Implementation checklist:
  - [x] 记录单一发布提交、标签检查和原子推送。
  - [x] 记录 Claude Code 和 Codex 如何固定市场目录到 vX.Y.Z。
  - [x] 演练正常的本地发布路径。能隔离验证安装时记录实际插件版本。
  - [x] 核对 CodeBuddy 固定版本路径、dsh 和 Trae 从标签取得发布内容的方式。在可用宿主的隔离配置中读回实际版本或内容。
- Acceptance: 文档命令可复现，正式发布等待独立授权。
- Verification: 本地演练、双语对照、官方命令说明。
- Rollback: 回退发行和安装文档。
- Status: done

## Checkpoints

## Verification / Review

- 2026-12-02 Step 2: PR #163 的候选通过 Ubuntu、macOS 和 Windows。安装验证覆盖 Claude Code、Codex、CodeBuddy 和标签目录的五宿主材料。用户已确认归档。[CI](https://github.com/hkwuks/TaskFlow/actions/runs/46849049721)

- 2026-12-02：#163 的 macOS smoke 暴露 BSD sed 将文件位的短横线视为文件名。统一让无文件参数的读入走标准输入。模拟拒绝短横线文件参数后，完整发布回归通过。补记已注册市场切换时的前置步骤。

- 2026-12-02 Step 2: 三种宿主的隔离试装及 dsh、Trae 的标签路径已核对，等待候选 GitHub CI。

- 2026-12-02 Step 1: 隔离测试验证准备模式、现有标签检查、同名分支及过期市场 ref 拒绝。现有正式目录也通过默认校验。

- 确认现有 v1.3.0 标签的目录比插件版本落后一代。官方文档确认两宿主均支持指定目录版本。
- 2026-12-02：隔离配置试装。测试仓库 main 已是 9.8.8，市场目录只写 ref v9.8.7。Claude Code 2.1.311 和 Codex CLI 0.167.2 都从 v9.8.7 安装，缓存清单读回 9.8.7。
- 2026-12-02：CodeBuddy 2.188.1 从 v9.8.7 的本地 Git checkout 注册市场并安装，缓存清单读回 9.8.7。没有采用未通过测试的远端市场 URL 追加 #版本入口。
- 2026-12-02：从已发布的 v1.3.0 隔离检出读回 dsh bundle 版本和 Trae 需要复制的 hook 配置及 Skill。此检查覆盖标签内容，宿主运行另计。
- 2026-12-02：复现 Windows Git Bash 对带斜线的 ref:path 参数转换。先解析精确标签，再只在检查器内部按对象读取市场目录和四份 manifest。
- PR #163 首轮 Ubuntu 冒烟发现发布文档精简后漏掉两条既有表述。保留发布不建开发任务和按贡献规范处理直接发布的要求，重新跑三平台。

- host-coverage/claude-code: verified | reference/host-checks.md
- host-coverage/codex: verified | reference/host-checks.md
- host-coverage/codebuddy: verified | reference/host-checks.md
- host-coverage/dsh: verified | reference/host-checks.md
- host-coverage/trae: verified | reference/host-checks.md

## Change Log

- 2026-12-01：按用户确认的双标签方向建立 v1。
- 2026-12-02：按用户要求移除重复绑定，收敛到一个公开版本标签。

## Follow-ups

## Version History

- v1 — planning.


## Pull request

- Summary: 让发布标签和市场安装指向同版，用单一 ref 固定。
- TaskFlow traceability: TF-20261201-0314e6，当前任务代码、文档和回归，目标 hkwuks/TaskFlow 的 main。
- Verification: 记录定向回归、差异检查、宿主覆盖及 GitHub CI。
- Review boundaries: 单独交付当前已批准范围，明确实际宿主覆盖边界。
