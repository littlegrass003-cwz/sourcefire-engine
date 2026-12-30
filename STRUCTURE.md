# 工作区与迁移

先定位打开的框架根目录，读取 .sf/config.json。路径以框架根为基准。v2 的 workspace_root 对应 <WORKSPACE_ROOT>，projects_root 若未设置则取 <WORKSPACE_ROOT>/projects。旧配置保留原项目集合，只有目录名为 projects 时才能推断父工作区，其他情况先确认。禁止把宿主技能目录当作工作区。

按需读取个人方法 methods/ 和中立知识 knowledge/。禁止默认读取私密访谈、财务、历史档案或其他项目。个人资料缺失时仍可使用基础技能。全局概念卡只描述原材料，在工作区内保存，先询问并得到确认后才能生成项目专属应用。禁止把项目资料回写到中立知识库。

## 示例配置

```json
{"version":2,"workspace_root":"../sourcefire-workspace","active_project":"社区面馆","language":"zh-CN"}
```

配置仅存于框架 .sf/config.json。active_project 和 active_account 是可选的单层目录名。自定义项目集合用 projects_root 覆盖。语言沿用用户偏好。

## 升级前

先将旧版知识库（knowledge/ 或 知识库/）、自定义资料和 .sf/config.json 备份到仓库外，再更新 Git。旧版已跟踪的资料在更新时会从工作树消失。若已更新，可从升级前的 Git 版本恢复公开文件，未提交内容依赖本地备份。

1. 通过 README 中的 upgrade 或 link 关联工作区。仅有自定义项目集合时先确认工作区，保留原 projects_root 作为覆盖项。
2. 将旧知识库放入工作区 knowledge/，同内容去重，冲突保留两版供核对。私人操作方法放 methods/。升级命令不自动搬动旧知识。项目应用仅放 projects/项目名/knowledge/。
3. templates/workspace 初始化个人目录，templates/project 初始化外部项目，templates/account 配合项目模板中的 review.md 和 output/ 建账号。profile、knowledge、method、decision 提供按需填写的空表。
4. check 验证配置与项目入口。旧宿主安装副本需重新安装。技能调用时按 sf-core-info 的项目关联规则执行。
