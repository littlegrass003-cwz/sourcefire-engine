# 🔥 SourceFire Framework

> 一套可跨 **Claude · ChatGPT · Codex · WorkBuddy** 使用的 AI 内容运营技能框架。
> 从选题、文案、剪辑、封面、发布，到私域成交、复盘、知识沉淀——一条流水线，30+ 个即装即用的 `sf-` 技能。

框架提供技能、工具与空模板。用户拥有工作区内的知识、方法、业务档案和作品。升级框架不会更新已有项目。

> **从旧版升级前**，先把旧知识库及本地修改备份到仓库外，再拉取新版。详见 [迁移步骤](STRUCTURE.md)。

## 安装

技能就是 `skills/<名字>/SKILL.md`，四个主流 Agent 工具都原生识别这个格式。按你的工具选一种：

```bash
# 克隆
git clone https://github.com/littlegrass003-cwz/sourcefire-framework.git
cd sourcefire-framework
```

| 工具 | 怎么装 |
| --- | --- |
| **Claude Code** | `cp -R skills/* ~/.claude/skills/` ，重启后 `/sf` 可用 |
| **WorkBuddy** | `cp -R skills/* ~/.workbuddy/skills/`（或在 WorkBuddy「技能」里上传 zip 技能包），重启生效 |
| **Codex** | `cp -R skills/* ~/.codex/skills/` |
| **Grok** | `cp -R skills/* ~/.grok/skills/` |
| **ChatGPT（网页/App）** | 不读本地技能目录。把整个文件夹给它，开场说一句：**“先读 AGENTS.md，再按它说的做”** |

> 也可以不装进技能目录，直接把**整个文件夹**交给工具当工作目录 —— 它读 `AGENTS.md` 就能拿到全套规则和技能。
> 消费版 ChatGPT / WorkBuddy 打开文件夹不会自动找入口文件，用那句开场白触发即可（详见下方「跨平台接入」）。

## 首次使用

在 AI 工具中打开框架目录，输入 `/sf`。可以创建工作区、关联已有工作区或先试用。先问工作区存放位置。每次创建项目若没说位置，先问是否沿用当前集合。也可直接说“在 ~/我的工作区/projects 新建社区面馆”。同名目录不会被覆盖。

可选命令行工具使用 Python 3。在框架根目录执行，已有工作区把 init 换成 link。

```bash
python3 tools/workspace.py init ../sourcefire-workspace
python3 tools/workspace.py create 社区面馆 --parent ../sourcefire-workspace/projects
python3 tools/workspace.py check
```

使用 `select 项目名` 切换。旧版标准 projects_root 使用 `upgrade` 升级配置并补齐缺少的顶层目录。自定义集合与旧知识库迁移见 [目录与迁移](STRUCTURE.md)。仅复制技能时仍需打开框架才能访问模板。

## 试一下

```text
/sf 我开了家社区小面馆，想做短视频引流，不知道从哪开始
```
`/sf` 会把你分诊到 `sf-core-info`（先把你这家店建成档案）→ `sf-media-xuanti`（出带钩子的选题）→ `sf-media-wenan-*`（写能直接念的口播）…… 一路带到发布和复盘。

单个技能也能直接点名用：

```text
/sf-media-wenan-richang 帮我写条揭秘型口播：外卖轻食到底有多少隐形热量
```

---

## 快速上手

1. 首次使用按上面的提示关联项目。已有有效关联时沿用当前项目。
2. **调用技能**：`/sf-media-wenan-richang 帮我写条揭秘型选题：[贴想法]` 或先用 `/sf` 主入口分诊。
3. 技能会自动读取**当前项目的人设+口播规则+合规红线**，参考**两级知识库**（全局理论 + 项目过往文案），对照红线自查后再创作。

> 不确定用哪个技能？直接用 `/sf`，一句话说清意图，自动分诊。

---

## 跨平台接入（Claude / ChatGPT / Codex / Grok / WorkBuddy）

目标：**不管用哪个工具打开这个文件夹，读到的信息都一样。** 实现方式是一个中立前门 `AGENTS.md` + 各平台一个 3 行薄壳指回它。

**谁会自动读、谁要你开一句口：**

| 平台 | 入口 | 开场 |
| --- | --- | --- |
| Claude / Claude Code | 自动读 `CLAUDE.md` | 无需，直接用 |
| Codex（OpenAI） | 自动读 `AGENTS.md` | 无需，直接用 |
| Grok | 把 `skills/*` 装进 `~/.grok/skills` | 开场贴：**先读 AGENTS.md，再按它说的做** |
| ChatGPT（网页/App） | 不自动读 | 开场贴：**先读 AGENTS.md，再按它说的做** |
| WorkBuddy | 把 `skills/*` 装进 `~/.workbuddy/skills`（或上传技能包） | 同上；或把这句写进 WorkBuddy 后台系统提示词 |

> 诚实提醒：消费版 ChatGPT 和 WorkBuddy **打开文件夹不会自动去找入口文件**——这是它们的机制限制，不是没配好。只要开场那一句（或后台配置）让它先读 `AGENTS.md`，后面就和 Claude 拿到同一套规则、同一套技能了。
>
> 技能分发没有中间层：四个工具都原生读 `skills/<名字>/SKILL.md`，直接把 `skills/` 随工作区一起发、或拷进各工具的技能目录即可。

---

## 目录结构

框架仅维护 skills、templates、tools 和文档。外部工作区分别保存 profile、knowledge、methods、management、projects、assets 和 archive。个人参考资料可留空。项目资料仅在当前项目内使用。

## 内容生产流水线（闭环）

```
① 建项目  sf-core-info（核心-信息收集：立项 + 中途变动改项目信息都用它）
② 选题    sf-media-xuanti     ← 调用 concepts反常识 + 爆款规律 + 受众痛点
       │ sf-media-xuanti-juzhen（新账号冷启动·赛道铺量）
③ 建卡    sf-media-loop        内容ID / 状态卡 / 产物路径
④ 问素材  sf-media-biandao / -gushi / -wenan
⑤ 成文案  sf-media-wenan-renshe / -richang / sf-media-xhs / sf-siyu-pyq / sf-media-fangxie
⑥ 后期    sf-media-jianji（剪辑） / sf-media-fengmian（封面）
⑦ 发布    sf-media-fabu（发布包/检查/归档）     直播：sf-media-zhibo
⑧ 复盘    sf-media-review  → 数据回填 → sf-media-loop 写回分发 → 系统越用越准 🔄

战略层旁路：sf-biz-junshi（商业模式会诊）/ sf-biz-brand（品牌内核提炼），不写文案不出选题
私域线：sf-siyu-jieda（接待）→ sf-siyu-huashu（成交）→ sf-siyu-fuma（复购转介绍）/ sf-siyu-sop（运营SOP）/ sf-siyu-fupan（私域复盘）
设计线：sf-design（分诊）→ sf-design-logo / -icon / -graphic / -interior
```

---

## 技能速查表

| 技能 | 作用 | 分组 |
|------|------|------|
| `/sf` | 主入口·一句话分诊到对应技能 | 路由 |
| `/sf-core-info` | 核心-信息收集：立项初期及中途任何变动改项目信息都用它 | 核心 |
| `/sf-media-xuanti` | 日常选题（7字段，必带反常识张力） | 自媒体 |
| `/sf-media-xuanti-juzhen` | 选题矩阵（8维度×7层级，100-240条铺赛道） | 自媒体 |
| `/sf-media-loop` | 内容生产闭环管理（内容ID/状态卡） | 自媒体 |
| `/sf-media-biandao` | 编导提问稿·统一版 | 自媒体 |
| `/sf-media-biandao-gushi` | 编导·故事版（建信任） | 自媒体 |
| `/sf-media-biandao-wenan` | 编导·卖点版（促转化） | 自媒体 |
| `/sf-media-wenan-renshe` | 写文案·人设版（六段式口播） | 自媒体 |
| `/sf-media-wenan-richang` | 写文案·日常版（20脚本+15开头） | 自媒体 |
| `/sf-media-xhs` | 小红书图文（850字+排版+互动） | 自媒体 |
| `/sf-media-fangxie` | 文案仿写（拆解+按项目人设仿写） | 自媒体 |
| `/sf-media-chaijie` | 爆款拆解（通用结构入库，不仿写） | 自媒体 |
| `/sf-media-jianji` | 自动剪辑（时间轴/字幕/B-roll/剪映执行清单） | 自媒体 |
| `/sf-media-fengmian` | 自动做封面（A/B版+出图提示词） | 自媒体 |
| `/sf-media-fabu` | 发布包+发布前检查+归档 | 自媒体 |
| `/sf-media-review` | 发布后数据回填+复盘写回项目记忆 | 自媒体 |
| `/sf-media-zhibo` | 直播整场口播+应对锦囊 | 自媒体 |
| `/sf-siyu-jieda` | 私域·新客接待（加微破冰建信任） | 私域 |
| `/sf-siyu-huashu` | 私域·成交话术（异议处理+促单） | 私域 |
| `/sf-siyu-fuma` | 私域·复购与转介绍 | 私域 |
| `/sf-siyu-pyq` | 朋友圈文案（真人口语·私域） | 私域 |
| `/sf-siyu-sop` | 私域·运营SOP与会员运营 | 私域 |
| `/sf-siyu-fupan` | 私域·复盘（加粉成本/转化/复购/流失） | 私域 |
| `/sf-biz-junshi` | 创业军师·商业模式会诊 | 商业 |
| `/sf-biz-brand` | 品牌内核与表达提炼（主张/slogan/文化墙） | 商业 |
| `/sf-know-zhishi` | 知识点沉淀（炼概念卡） | 知识 |
| `/sf-design` | 设计子入口·分诊 | 设计 |
| `/sf-design-logo` | 品牌Logo/标识概念+生成提示词 | 设计 |
| `/sf-design-icon` | 功能图标集与图标系统 | 设计 |
| `/sf-design-graphic` | 平面设计/物料/文化墙 | 设计 |
| `/sf-design-interior` | 室内空间设计与三维出图 | 设计 |

---

## 新增项目

直接说 `/sf 在 ~/工作资料/项目 下新建「街角咖啡」并关联`。按提示补充项目资料和合规要求，再把过往文案放入项目内的 `knowledge/`。真实资料始终放在框架外。

---

## 新增/修改技能

**只在 `skills/<技能名>/SKILL.md` 里写长逻辑**（真源唯一）。各工具原生读 `skills/<名字>/SKILL.md`，没有中间指针层——改技能只改这一处。
平台级入口（`CLAUDE.md`/`CHATGPT.md`/`WORKBUDDY.md` + `AGENTS.md` 里的 host 表）是跨平台契约——新增平台只加一个 3 行薄壳指回 `AGENTS.md`，绝不另写一套规则。

详细权威顺序与公私边界见 `SOURCE_OF_TRUTH.md`；Agent 工作规则见 `AGENTS.md`；更详细的系统地图见 `STRUCTURE.md`。

---

## 贡献 & 反馈

欢迎 issue / PR。技能的长逻辑只改 `skills/<名字>/SKILL.md`，不要提交个人知识库或工作区资料（见 `AGENTS.md` 的「Knowledge Write Rule」）。

## License

Apache License 2.0 · © 2026 SourceFire. 见 [`LICENSE`](LICENSE)。
