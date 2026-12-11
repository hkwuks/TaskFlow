# Spec — PR、Issue 模板与 CI 的仓库规则
> Task version: v1

## Objective and Success Criteria

实现 PRD A1–A5。通过仓库文件、阶段操作的输入、证据位置和校验结果验证，不以发现某个目录或填了标题为验收。

## Architecture Boundaries and Responsibilities

- 由 `repo-rules` 共用目标项目解析结果。贡献规范的根与子项目继承逻辑继续负责已有两类 Markdown；托管平台文件按 Git 根解释。
- 托管配置发现是只读的。优先采用明确的目标和平台信息，再依据此目标的托管远端和仓库结构；遇到未知或互相冲突的线索则输出明确的下一步。其他平台可以显式给出仓库内有效路径。
- TaskFlow Skill 和阶段命令把发现结果带到开工、准备 PR/MR、准备 Issue 和 CI 规划/交付。Agent 负责阅读、选择模板、形成正文、核实事实。共享命令负责路径与空内容的可重复检查，不推断用户意图。

## Project Structure / Affected Files

- `hooks/repo-rules` 及必要的共享实现负责解析和核对。`hooks/templates/` 提供平台适配的参考模板。`skills/taskflow/` 记录阶段入口及填充标准。
- `.github/ISSUE_TEMPLATE/` 新增本仓库 Bug 及功能建议模板。聚焦夹具接入现有 Bash、Windows smoke 入口。

## Interfaces, Data Flow, and Contracts

1. 开工预检继续定位 `CONTRIBUTING.md` 和 `CODE_STYLE.md`，追加 PR/MR、Issue 和 CI 的已找到、缺失或需要指定。现有文件时列出实际路径，多个候选时列出选择依据。未经用户同意的操作只输出，不创建目录。
2. 阶段核对接受明确的用途。生成 PR/MR、Issue 正文时，先读所选仓库模板及相应事实，再要求正文文件至少包含实际内容。通用校验拒绝只剩标题、注释、空白、占位或没填的清单。自定义字段的语义和人工取舍由 Agent 按原模板核对。
3. 默认模板是可读的参考稿，含针对本类型的指导。安装时 Agent 用仓库事实和规则定制模板。已经存在适用模板时不得安装第二套覆盖项目选择，也不得向 PR/Issue 发布空稿。Issue 表单与 Markdown 模板由宿主细节区分。
4. CI 发现输出配置文件和用途线索。Agent 从贡献文档、脚本或目前 CI 取出检查命令、准备环境以及可验证结果。涉及创建 CI 时记录真实命令来源，使用明示的 runner 和触发条件，核验成功和失败。若只是发现或引用，保留现有 CI 与适用路径。
5. 启用某项检查仅影响实际用到该项的计划或提交。把确认的替代或暂缓说明留在相应计划或交付记录，避免无关项阻塞项目。

## Invariants and Compatibility

- 保留现有 `repo-rules show/create/preflight/approve/check` 的贡献规范入口。用同一只读路径和分阶段规则支持五个 Agent。
- 不从项目子目录推断托管平台原生模板位置，不把链接到仓库外的路径作为本地证据。已有管线和模板由其原生位置与规则决定。
- 不借用示例命令冒充项目测试，不把 CI 配置存在误报为验证已执行或 CI 已通过。

## Validation and Error Semantics

- 报告缺失时给平台或显式路径下一步。阶段核对拒绝无正文或无证据的生成请求，保留原文件并允许纠正后复核。
- 根据命令用途区分仅有远程发布、手动流程与测试型 CI，无证据时直接报告未知。自托管与其他托管均可由与任务对应的证据说明替代。
- 同时覆盖有效正文和占位内容、无主张的 CI、实际失败退出码、工作树和宿主接线。

## Code and Test Constraints

- 对其公共能力用现有 Bash、Windows 测试入口做夹具验证。先编写能失败的最小回归，再实现。GitHub/GitLab 的路径和触发方式用公开文档核对。
- Windows PowerShell/Git Bash 与 Linux/macOS 保持同一契约，五宿主按当前可验证的原生接线或事件夹具报告结果及限制。

## Design Decisions and Alternatives

- 采用共享只读检查和适用阶段核对，普通开工不会写配置，审批不要求无关资产。
- CI 复用仓库命令并验证其行为。默认模板示例用于引导撰写，仓库模板及实际正文均要结合项目填写。

## Open Questions

- 开始改代码前，以仓库现有参数解析与阶段记录为基准，确定新增命令的最小参数集合。
