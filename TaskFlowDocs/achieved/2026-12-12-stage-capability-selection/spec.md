# Spec — 阶段工具选择和贡献引用

> Task version: v1

## Objective and Success Criteria

同一个阶段先完成实际选用或可复核的无候选判断。用于开写的记录同时支持后续报告和验证。审批之前能发现贡献格式错误。

## Architecture Boundaries and Responsibilities

- Agent 查看本轮实际可用的技能、MCP、工具或子代理，依据当前阶段的产物判断用途。
- 宿主继续用既有选用与调用绑定。对于不可观察的真实使用，Agent 走已有显式登记。
- TaskFlow 核对证据结构、任务版本与阶段归属、现存选择和产物定位。技术校验与 Agent 的语义判断分工明确。

## Project Structure / Affected Files

共享 CLI、能力记录校验及编辑门、TaskFlow 的入口指引、共用测试和必要的宿主入口验证。

## Interfaces, Data Flow, and Contracts

- Unaided 命令保留已有阶段和概念类别，追加实际已核对的来源。结果明确选「无候选」或「候选名称与逐项排除理由」。一次调用只能选择一种结果。
- 继续沿用工作树锁及已有任务、版本、阶段、序号绑定。核对详情随该次 Unaided 证据保存，审批读取同一条记录，Plan 仍可以用概念类别做摘要。
- 新增只读贡献预检入口。由调用者指定阶段，TaskFlow 依据登记提取能力，并复用审批时的贡献校验。失败时给出正确行格式和阶段允许的文件范围。
- 例：Plan 的贡献指向实际含步骤的 Plan 标题，Test 可指向 Plan 或 Spec 中的真实验证设计。贡献行要说清该能力对步骤或验证方案的具体影响。

## Invariants and Compatibility

- 每条新 Unaided 证据仅服务既定工作树、任务版本和阶段。既有选用或真实调用须先按原有纠正流程处理。
- 已批准或归档的任务保留原历史。待批准版本发现没有核对内容的 Unaided 时告知如何纠正，允许沿用原有版本继承约束。
- 不写死工具、插件名或候选集。缺少插件时以当前宿主实际能力为准。

## Validation and Error Semantics

缺核对来源、空理由、重复候选、混合结果、当前选用冲突先报错且不写证据。只读预检报错给出期待格式，错误标题及错误能力均失败。真实贡献是否充足仍由 Agent 审阅。

## Code and Test Constraints

复用现有阶段和 Markdown 解析。用共享 Bash 入口验证所有宿主。沿用仓库 Windows 启动路径和多平台 CI 的测试命令。

## Design Decisions and Alternatives

要求具体核对证据可以覆盖不同宿主和安装组合。自动判断候选适用性需要完整的能力清单与语义来源，当前仓库无法统一保证。

## Open Questions

无。
