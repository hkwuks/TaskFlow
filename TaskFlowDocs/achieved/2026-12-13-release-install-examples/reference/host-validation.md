# 五宿主固定版本安装验证

覆盖发布脚本和两份真实 README 的安装路径。采用隔离 Git 夹具，未在实际宿主安装合成版本。

## host-coverage/claude-code

- Evidence: 两份真实 README 在临时仓库写入相同的 Claude marketplace Git 标签，匹配 Claude 清单中的合成版本；发布检查通过。

## host-coverage/codex

- Evidence: 两份真实 README 都自动更新 --ref。分别把任意一份改回旧版，发布检查都拒绝并指到对应文件。删掉中文 Codex 命令时，release-version 未改写任何原文件。

## host-coverage/codebuddy

- Evidence: 两个语言的本地 marketplace 路径与更新后 clone 目录匹配。恢复旧目录会被拒绝，catalog 版本一致。

## host-coverage/dsh

- Evidence: 两个语言的 dsh plugin add 本地目录都随版本更新。发布回归删除 dsh 命令的反例被拒绝；package.json 仍按同一版本更新。

## host-coverage/trae

- Evidence: 验证两个语言的版本化 clone 标签和目标目录，以及 Trae 从同一检出读取安装文件的路径描述。仓库原有宿主 Hook 接线不参与此发布维护变更。
