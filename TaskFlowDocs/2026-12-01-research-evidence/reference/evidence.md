# 研究证据索引

## E-01

- Source: https://learn.chatgpt.com/docs/automations?surface=app
- Finding: Codex 的本地定时任务可以在项目目录或独立工作树运行。依赖本地文件的运行需要对应机器和应用可用。宿主创建日程后，任务提示可以使用已配置的工具或技能。
- Verify: 打开官方文档的本地项目和插件／技能段落。核对该能力描述没有替任何插件的候选分支证明具体执行成功。
- Limitation: 文档说明宿主能力及前提。任务的窗口计算、检查点、工作树释放与关闭回执仍需通过实际运行核对。

## E-02

- Source: Git 基线 `92b10c6` 的 `hooks/task-run-context` 和 `hooks/task-dispatch`。
- Finding: v1 的列表从已存在的窗口文件读取结果。派发入口接受一个已经给出的窗口。因此只能看到已留下记录的窗口，不能发现整周从未运行。
- Verify: 在基线运行 `git show 92b10c6:hooks/task-run-context`，查看 `list_records` 的文件枚举。再用 `git show 92b10c6:hooks/task-dispatch` 核对参数和转发路径。
- Limitation: 该检查描述候选版本开发之前的 v1 行为。它证明为什么 v2 需要从计划推导窗口。它不能证明另一个已配置日程实际触发。
