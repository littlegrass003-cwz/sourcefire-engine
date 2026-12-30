# Source of Truth

Framework rules live in this file and AGENTS.md. Skill logic lives in skills/*/SKILL.md. Ship only generic skills, tools, docs and blank templates. Never ship local config, personal libraries, client data or generated work. Review staged paths and content before pushing.

先定位打开的框架根目录，读取 .sf/config.json。路径以框架根为基准。v2 的 workspace_root 对应 <WORKSPACE_ROOT>，projects_root 若未设置则取 <WORKSPACE_ROOT>/projects。旧配置保留原项目集合，只有目录名为 projects 时才能推断父工作区，其他情况先确认。禁止把宿主技能目录当作工作区。

按需读取个人方法 methods/ 和中立知识 knowledge/。禁止默认读取私密访谈、财务、历史档案或其他项目。个人资料缺失时仍可使用基础技能。全局概念卡只描述原材料，在工作区内保存，先询问并得到确认后才能生成项目专属应用。禁止把项目资料回写到中立知识库。
