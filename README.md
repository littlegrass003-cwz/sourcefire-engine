# 🔥 SourceFire Framework

> 一套可跨 **Claude · ChatGPT · Codex · WorkBuddy** 使用的 AI 内容运营技能框架。
> 从选题、文案、剪辑、封面、发布，到私域成交、复盘、知识沉淀——一条流水线，30+ 个即装即用的 `sf-` 技能。

一套"**通用技能 + 项目资料 + 全局知识库**"的短视频/图文内容创作框架。

**核心设计**：技能干净通用、资料按项目分开存放；技能干活时自动读取当前项目的人设/口播规则/合规红线/过往文案。**换业务只换项目文件夹，技能不动。**

**它是什么 / 不是什么**
- ✅ 一套 Markdown 技能包 + 一个可复用的内容方法论知识库 + 一套空项目模板。零依赖、纯文件、可读可改。
- ❌ 不是一个要安装运行的程序，不含任何真实客户数据（真实项目在各自私有仓库，本框架只给干净的工具和模板）。

---

## 安装（30 秒）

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

## 首次使用：关联或新建项目

在 AI 工具中打开下载好的 `sourcefire-framework`，允许工具访问你指定的外部项目目录。以前复制安装过技能的用户，请先按上表更新安装副本。只使用网页对话且没有本地文件权限时，无法自动创建目录或保存关联。

调用 `/sf` 或单独调用任一 `sf-*` 技能时，AI 会先按技能说明检查本地关联。没有关联时会询问项目地址或新建位置。也可以直接告诉它，以下示例任选一条，把路径和项目名换成自己的。

| 你想做什么 | 可以直接这样说 |
| --- | --- |
| 关联已有项目 | `/sf 关联 ~/工作资料/项目/社区面馆` |
| 从多个项目中选择 | `/sf 我的项目都在 ~/工作资料/项目，帮我选一个关联` |
| 第一次建项目 | `/sf 在 ~/工作资料/项目 下新建「社区面馆」并关联` |
| 直接使用技能 | `/sf-media-xuanti 关联 ~/工作资料/项目/社区面馆，帮我做选题` |
| 切换项目 | `/sf 切换到同目录下的「街角咖啡」` |

每次新建若未指定位置，AI 会先问建在哪里。可以沿用当前集合，也可以选新目录。用户只维护自己的项目。标准模板由框架维护，更新框架不会覆盖已创建的项目，同名目录不会被覆盖。

已有项目会就地使用，不搬动文件。新项目会从框架内的 `projects/_template/` 复制空模板，再由 `sf-core-info` 引导填写资料。支持旧版 `项目信息.md`、`合规红线.md` 和 `复盘.md`。多个候选时先选项目，避免混用资料。

<details>
<summary>目录结构与本地配置（通常无需手动编辑）</summary>

```text
工作目录/
├── sourcefire-framework/
│   ├── .sf/config.json
│   └── projects/_template/
└── sourcefire-workspace/
    └── projects/
        └── 社区面馆/
            └── project-info.md
```

AI 将关联保存在框架的 `.sf/config.json`，Git 默认忽略该文件。下次调用会重新验证。目录搬家后直接提供新地址即可。

```json
{
  "projects_root": "../sourcefire-workspace/projects",
  "active_project": "社区面馆"
}
```

`<PROJECTS_ROOT>` 代表项目集合目录，路径相对于框架根目录解析，也可使用绝对路径。`active_project` 是选中的子目录名。没有配置时先检查上面的默认位置。这些检查由支持文件操作的 AI 按技能指令执行。

</details>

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

```
sourcefire-framework/
├── AGENTS.md              ← 跨平台统一前门 + Agent 操作规则（最高优先级，任何平台先读这个）
├── CLAUDE.md              ← Claude 薄壳入口（指回 AGENTS.md）
├── CHATGPT.md             ← ChatGPT 薄壳入口（指回 AGENTS.md）
├── WORKBUDDY.md           ← WorkBuddy 薄壳入口（指回 AGENTS.md）
├── SOURCE_OF_TRUTH.md     ← 文件权威顺序 + 公私边界
├── STRUCTURE.md         ← 系统地图（更详细）
├── README.md              ← 本文件（系统说明书）
│
├── skills/                ← 技能真源：长逻辑只写在这里（32 个，按领域分组）
│   ├── sf/                      主入口·分诊到领域(自媒体/商业/设计/知识/项目)
│   │
│   ├── sf-core-info/            核心-信息收集（立项初期 + 中途任何变动改项目信息都用它）
│   │
│   ├── sf-media-xuanti/         自媒体·选题（含反常识钩子）
│   ├── sf-media-xuanti-juzhen/  自媒体·选题矩阵（赛道全景铺量）
│   ├── sf-media-loop/           自媒体·内容生产闭环管理（内容ID/状态卡）
│   ├── sf-media-biandao/        自媒体·编导提问稿·统一版
│   ├── sf-media-biandao-gushi/  自媒体·编导·故事版（建信任）
│   ├── sf-media-biandao-wenan/  自媒体·编导·卖点版（促转化）
│   ├── sf-media-wenan-renshe/   自媒体·写文案·人设版（六段式口播）
│   ├── sf-media-wenan-richang/  自媒体·写文案·日常版（20脚本+15开头）
│   ├── sf-media-xhs/            自媒体·小红书图文（850字+排版+互动）
│   ├── sf-media-fangxie/        自媒体·文案仿写（拆解+按项目人设仿写）
│   ├── sf-media-chaijie/        自媒体·爆款拆解（只研究入库，不仿写）
│   ├── sf-media-jianji/         自媒体·自动剪辑（时间轴/字幕/B-roll）
│   ├── sf-media-fengmian/       自媒体·自动做封面（A/B版本+出图提示词）
│   ├── sf-media-fabu/           自媒体·发布包+发布前检查+归档
│   ├── sf-media-review/         自媒体·发布后数据回填+复盘写回项目记忆
│   ├── sf-media-zhibo/          自媒体·直播话术（整场口播+应对锦囊）
│   │
│   ├── sf-siyu-jieda/           私域·新客接待（公域加微后破冰建信任）
│   ├── sf-siyu-huashu/          私域·成交话术（异议处理+促单）
│   ├── sf-siyu-fuma/            私域·复购与转介绍
│   ├── sf-siyu-pyq/             私域·朋友圈文案（真人口语）
│   ├── sf-siyu-sop/             私域·运营SOP与会员运营
│   ├── sf-siyu-fupan/           私域·复盘（加粉成本/转化/复购/流失）
│   │
│   ├── sf-biz-junshi/           商业·创业军师（商业模式会诊）
│   ├── sf-biz-brand/            商业·品牌内核与表达提炼（主张/slogan/文化墙）
│   │
│   ├── sf-know-zhishi/          知识·知识点沉淀（炼概念卡）
│   │
│   ├── sf-design/               设计·子入口·分诊
│   ├── sf-design-logo/          设计·品牌Logo/标识概念+生成提示词
│   ├── sf-design-icon/          设计·功能图标集与图标系统
│   ├── sf-design-graphic/       设计·平面设计/物料/文化墙
│   └── sf-design-interior/      设计·室内空间设计与三维出图
│
├── projects/
│   └── _template/            新建项目时复制到外部工作区
│
└── knowledge/                 ← 全局弹药（理论+模版，所有项目共用）
    ├── INDEX.md              总索引
    ├── concepts/             原子概念卡（定义+反直觉点+三型用法+选题角度）
    ├── books/                读书笔记原料（含 _选题理论书单 14本）
    └── reference/
        ├── aidemeng/         文案结构模版库 361 文案结构模版（先读 索引.md）
        ├── 脚本模型库.md      20脚本模型 + 15开头公式（抖音口播用）
        ├── 小红书框架库.md    30框架 + 20排版（小红书图文用）
        └── breakdown/           sf-media-chaijie 入库的爆款拆解（通用结构）
```

---

## 两条设计原则

1. **技能通用、资料分项目**
   所有 `sf-` 技能零项目私货，`skills/*/SKILL.md` 可直接传公开框架 / 换项目用。
   项目专属的说话方式、卖点、合规写进 `<PROJECTS_ROOT>/<项目>/口播规则.md`，技能运行时自动读取优先遵循。

2. **选题底层是人性**
   概念卡 = 理论弹药；反常识 = 钩子引擎；真实独家素材 = 护城河。
   公式：`真实 + 独家 + 反常识 + 戳痛点` = 能打的选题。

---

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

欢迎 issue / PR。技能的长逻辑只改 `skills/<名字>/SKILL.md`，知识库概念卡保持中立通用（不绑任何具体项目，见 `AGENTS.md` 的「Knowledge Write Rule」）。

## License

Apache License 2.0 · © 2026 SourceFire. 见 [`LICENSE`](LICENSE)。

全局知识库兼容旧目录。框架内没有 `knowledge/` 时使用已有的 `知识库/`，不另建副本。项目专属知识始终留在外部项目中。
