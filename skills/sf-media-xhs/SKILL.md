---
name: sf-media-xhs
description: |
  小红书图文文案。850字内、有排版、强互动、易截图——按选题从「小红书框架库」30框架+20排版选结构，开头3行抓人、文末设互动、段落式输出。区别于抖音口播。
source_of_truth: skills/sf-media-xhs/SKILL.md
---

> **调用前先检查项目关联**。先定位用户打开的框架根目录（含 AGENTS.md 和 skills/sf/），读取其 `.sf/config.json`，按 `skills/sf-core-info/SKILL.md` 的「项目关联」节检查并复用当前项目，再执行本技能。未关联就询问已有项目地址或新建位置和名称，已提供则直接处理。仅执行该节，不触发建档访谈。

# sf-media-xhs

> This file is the project-level source of truth for this sf skill. Historical notes below that mention `_prompts源` or `save_skill` are legacy context only. Maintain long-form logic here.


> 技能 `/sf-media-xhs` 的源文件备份。改这里不自动生效，改完需用 save_skill 同步。
> description: 小红书图文文案。850字内、有排版、强互动、易截图——按选题从「小红书框架库」30框架+20排版选结构，开头3行抓人、文末设互动、段落式输出。区别于抖音口播。
> 来源：用户提供「小红书爆款文案创作专家」prompt(100框架+50排版)，按系统改造：①100框架精简为30精华存入 knowledge/reference/小红书框架库.md(原100作附录) ②自动读项目档案+合规 ③接 sf-media-xuanti 选题。**不与文案结构模版库/脚本模型库合并**——小红书图文与抖音口播用途不同，各自独立。

## 核心
- 定位：小红书图文笔记(≠抖音口播)。视频口播用 sf-media-wenan-renshe/richang。
- 弹药：`knowledge/reference/小红书框架库.md`(30内容框架+20排版+四大原则+字数结构)、concepts。
- 流程：选题分析→挑内容框架→挑排版→按框架+排版创作守四大原则。
- 硬规则：≤850字(开头100-150/主体500-600/结尾100-150)；开头3行抓人；文末必设互动；**段落格式输出不要无序列表**；真实合规。
- 输出：【选题分析】(用户/痛点/价值/框架/排版)+【文案正文】。

## 三套文案弹药库的分工
- 文案结构模版库361模版 + 脚本模型库 → 抖音视频口播(sf-media-wenan-*)
- 小红书框架库 → 小红书图文(sf-media-xhs)
各自独立，因用途不同。
