# 托管平台约定及本仓库证据

- GitHub PR 模板支持仓库根、docs 和 .github。多个模板可以从 PULL_REQUEST_TEMPLATE 目录选择。模板在默认分支落地后供用户使用。[GitHub PR 模板](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)
- GitHub Issue 模板支持 Markdown 与表单。选择器的 config.yml 只是配置。[GitHub Issue 模板](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- GitHub Actions 工作流位于 .github/workflows。配置中的事件触发及 job 决定何时执行实际检查。[GitHub 工作流语法](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- GitLab 的 MR/Issue 原生模板位于 .gitlab 内对应目录，项目或群组设置也可能提供模板。[GitLab 模板](https://docs.gitlab.com/user/project/description_templates/)
- GitLab CI 通常使用仓库根的 .gitlab-ci.yml，项目设置可以另选路径。本地发现不能证明服务器端没有另设配置。[GitLab CI 配置位置](https://docs.gitlab.com/ci/pipelines/settings/)
- TaskFlow `main@18521cc` 的 `.github/pull_request_template.md` 和 `.github/workflows/hooks.yml` 均可从 Git 树读取。没有仓库自有的 Issue 模板。`CONTRIBUTING.md` 已规定提交 PR 前读取其模板。
