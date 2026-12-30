# 工作区与迁移

引擎 .sf/config.json 只记录 workspace_root 和本地偏好。v3 从工作空间 .sf/workspace.json 读取 active_project、active_account 和可选 projects_root。默认集合是工作空间的 projects/。兼容 v2 引擎配置，旧相对路径以引擎根解析。<PROJECT_ROOT> 指选中的项目目录。切换空间先清空旧项目上下文，再验证目标空间自己的选择。

工作空间仅管理项目。profile、methods、knowledge、management、assets 和 archive 均相对当前项目。项目内 knowledge/concepts 保存中立资料，确认后再写项目应用。禁止默认读取其他项目、工作空间旧共享目录、财务或私密访谈。

## 示例配置

```json
{"version":3,"workspace_root":"../sourcefire-workspace","language":"zh-CN"}
```

上面的配置保存在引擎 .sf/config.json。项目选择存放在工作空间 .sf/workspace.json。active_project 和 active_account 是可选的单层目录名。自定义项目集合用 projects_root 覆盖。语言沿用用户偏好。

## 升级前

先将旧版知识库（knowledge/ 或 知识库/）、自定义资料和 .sf/config.json 备份到仓库外，再更新 Git。旧版已跟踪的资料在更新时会从工作树消失。若已更新，可从升级前的 Git 版本恢复公开文件，未提交内容依赖本地备份。

1. 通过 README 中的 upgrade 或 link 关联工作区。仅有自定义项目集合时先确认工作区，保留原 projects_root 作为覆盖项。
2. 确认资料归属后，将旧知识库放入对应项目的 knowledge/，同内容去重，冲突保留两版供核对。私人操作方法放 methods/。升级命令不自动搬动旧知识。项目应用仅放 projects/项目名/knowledge/。
3. templates/workspace 初始化项目容器，templates/project 初始化外部项目，templates/account 配合项目模板中的 review.md 和 output/ 建账号。profile、knowledge、method、decision 提供按需填写的空表。
4. check 验证配置与项目入口。旧宿主安装副本需重新安装。技能调用时按 sf-core-info 的项目关联规则执行。
