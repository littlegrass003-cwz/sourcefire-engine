# Source of Truth

SourceFire Engine rules live in this file and AGENTS.md. Skill logic lives in skills/*/SKILL.md. Ship only generic skills, tools, docs and blank templates. Never ship local config, personal libraries, client data or generated work. Review staged paths and content before pushing.

引擎 .sf/config.json 只记录 workspace_root 和本地偏好。v3 从工作空间 .sf/workspace.json 读取 active_project、active_account 和可选 projects_root。默认集合是工作空间的 projects/。兼容 v2 引擎配置，旧相对路径以引擎根解析。<PROJECT_ROOT> 指选中的项目目录。切换空间先清空旧项目上下文，再验证目标空间自己的选择。

工作空间仅管理项目。profile、methods、knowledge、management、assets 和 archive 均相对当前项目。项目内 knowledge/concepts 保存中立资料，确认后再写项目应用。禁止默认读取其他项目、工作空间旧共享目录、财务或私密访谈。
