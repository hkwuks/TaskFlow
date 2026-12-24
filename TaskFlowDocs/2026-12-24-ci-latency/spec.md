# Spec — Optimize CI latency with isolated parallel Windows tests and verifiable local-re
> Task version: v1

## Objective and Success Criteria

## Architecture Boundaries and Responsibilities

## Project Structure / Affected Files

## Interfaces, Data Flow, and Contracts

- Windows smoke 分为核心、两组重型夹具、远端 Todo 夹具四个独立作业；默认 all 和本地 fixtures 保持覆盖所有原有测试。
- 仅当四个 Windows 作业及其他平台均成功时才复用完整 smoke；若本地完整 fixtures 的所有者证明与环境匹配，两组夹具均可复用该证明。单独复用核心作业必须核实同一 PR、基线、祖先、记录和已执行的成功作业，并限定变更路径。
- 本地可用 `python tools/ci-reuse.py windows-core-impact origin/main` 检查核心影响；输出 unchanged 只是资格判断，不表示测试已通过。
- 本地 `python tools/ci-reuse.py impact origin/main` 使用 CI 原有路径分类，并考虑未暂存及未跟踪文件；未知情况默认需要全部检查。
- 本机先对干净的已提交树运行 `local-ci-evidence.py run <shard>`，推送后由仓库所有者用 `publish <shard>` 发布；CI 对实际检出的树及选定环境字段逐项匹配。结果存于 Git 元数据，不上传测试日志或敏感数据。
## Invariants and Compatibility

- 每个分片在独立 GitHub 托管机执行；不合并共享目录或删除既有测试。
- 本机结果通过仓库所有者的 GitHub commit status 上传；匹配提交、分片、系统和工具版本且最新可信状态成功时可跳过相应分片。该声明依赖对所有者和本机的信任，并非远程证明测试执行。
- 未能验证来源、提交或执行环境的本地记录不得触发 CI 跳过。
- 已开启的 CI 可能先于本机结果发布执行检查，需要重跑；未复用的其他平台仍在 CI 独立运行。
## Validation and Error Semantics

## Code and Test Constraints

- 先构造缺失分片的拒绝复用测试；验证原有成功路径及所有失败回退。
- Windows 独立分片必须各自运行，并检查覆盖和退出码；本地测试环境须隔离临时和 Codex 工作树路径。
## Design Decisions and Alternatives

## Open Questions
