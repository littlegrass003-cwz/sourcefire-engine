---
name: sf-media-chaijie
description: |
  爆款拆解。对别人的爆款做深度结构拆解——分段结构/钩子留人/爆点归因(人性按钮+反常识)/可复用套路提炼，可沉淀进知识库当弹药。区别于sf-media-fangxie，本技能只研究不仿写。
source_of_truth: skills/sf-media-chaijie/SKILL.md
---

> **工作区检查**：先定位用户打开的 SourceFire Engine 根目录，按 `skills/sf-core-info/SKILL.md` 的「项目关联」节解析 `.sf/config.json`。仅按任务需要关联项目，不自动访谈。只选用当前项目的知识与方法，未提供时用用户材料和基本流程，禁止假称读过资料。

# sf-media-chaijie

> This file is the project-level source of truth for this sf skill. Historical notes below that mention `_prompts源` or `save_skill` are legacy context only. Maintain long-form logic here.


> 技能 `/sf-media-chaijie` 的源文件备份。改这里不自动生效，改完需用 save_skill 同步。
> description: 爆款拆解。对别人的爆款做深度结构拆解——分段结构/钩子留人/爆点归因(人性按钮+反常识)/可复用套路提炼，可沉淀进知识库当弹药。区别于sf-media-fangxie，本技能只研究不仿写。

## 与 sf-media-fangxie 的分工
- sf-media-fangxie = 拆解+仿写（生产你的文案）
- sf-media-chaijie = 只深度拆解研究（看懂+提炼+入库，喂养知识库），不直接仿写

## 核心
- 输入：别人的爆款原文/截图 + 体裁 + (可选)数据 + (可选)为哪个项目研究。
- 拆解报告6部分：①一句话定性 ②结构拆解(分段+结构命名+作用) ③钩子与留人(开头公式/推动力节点/完播设计) ④爆点归因(人性按钮+反常识X→Y+情绪/价值/社交三层+数据) ⑤可复用套路提炼(抽象成结构公式+对照文案结构模版库/脚本模型/小红书框架+换皮指南) ⑥能否用到我的项目(读项目信息判适配+合规)。
- 沉淀入库：仅经用户要求将公开材料的中立分析写入 <PROJECT_ROOT>/knowledge/concepts，不从私有项目反向提炼；对标爆款→`<PROJECTS_ROOT>/<项目>/knowledge/viral-reference/`。
- 原则：客观讲机制、提炼可操作、拆解≠抄袭。
- 联动：套路交 fangxie/wenan/xhs 用，选题角度回流 sf-media-xuanti。
