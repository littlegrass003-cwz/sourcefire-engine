# SourceFire Engine

![BYTE 指向 /sf，火星依次亮起。星星之火，可以燎原。](docs/images/byte/start.gif)

**让 AI 成为你的项目第二大脑。** 从定位、公域获客到私域成交，把每次复盘的经验留在项目里，供下一次决策参考。

![SourceFire 操作流程：从 /sf 进入，建档定位，开展公域内容和私域跟进，复盘后用项目记录调整下一轮经营](docs/images/byte/workflow.png)

跟着 BYTE 试一次。输入 `/sf`，用一句话说清你想解决的问题，引擎会帮你选择下一步。

[查看流程大图](docs/images/byte/workflow.png) · [获取 BYTE 素材](#吉祥物-byte) · [快速开始](#快速开始) · [日常使用](#日常使用) · [技能目录](#技能目录) · [命令行](#命令行) · [迁移与备份](#迁移与备份)

> 从旧版升级？请先把仓库内的 `知识库/`、`knowledge/`、旧项目和本地配置备份到仓库外，再更新代码。新版不再随引擎分发知识库。

## 快速开始

### 1. 下载并打开引擎

下载仓库压缩包并解压，或在终端运行以下命令。

```bash
git clone https://github.com/littlegrass003-cwz/sourcefire-engine.git
cd sourcefire-engine
```

用支持本地文件操作的 AI 工具打开整个 `sourcefire-engine` 目录。使用现有技能无需先复制到全局技能目录。各工具对斜杠命令和文件访问的支持不同。

| 工具 | 从哪里开始 |
| --- | --- |
| <img src="docs/images/platforms/codex.png" width="22" height="22" align="absmiddle" alt=""> **Codex** | 打开项目后读取 [AGENTS.md](AGENTS.md) |
| <img src="docs/images/platforms/claude-code.png" width="22" height="22" align="absmiddle" alt=""> **Claude Code** | [CLAUDE.md](CLAUDE.md) 指向同一份规则 |
| <img src="docs/images/platforms/grok.png" width="22" height="22" align="absmiddle" alt=""> **Grok** | 在能访问引擎文件的会话中发送下面的开场语 |
| <img src="docs/images/platforms/chatgpt.png" width="22" height="22" align="absmiddle" alt=""> **ChatGPT** | 在能访问引擎文件的会话中发送下面的开场语 |
| <img src="docs/images/platforms/workbuddy.png" width="22" height="22" align="absmiddle" alt=""> **WorkBuddy** | 在能访问引擎文件的会话中发送下面的开场语 |

```text
先读 AGENTS.md，再读 skills/sf/SKILL.md。帮我检查当前工作空间，列出可以选择的项目。
```

如果工具不识别 `/sf`，直接用这句开场语。没有本地文件权限时可以用提供的材料临时体验，但无法在电脑上保存项目或切换配置。

### 2. 选择工作空间

第一次使用时，告诉 AI 你希望把资料放在哪里。下面三种说法任选一种。

| 情况 | 可以直接这样说 |
| --- | --- |
| 第一次使用 | `/sf 在引擎旁边新建 sourcefire-workspace，作为我的工作空间。` |
| 已有工作空间 | `/sf 关联 ~/工作资料/公司工作区，先列出 projects 下的项目。` |
| 暂时体验 | `/sf 只分析我接下来提供的文案，这次不建档、不保存。` |

### 3. 创建或选择项目

```text
/sf 在当前工作空间的 projects 下新建「社区面馆」并选中。
这是一家社区午餐店，主要服务附近上班族。
本周想让新顾客了解午餐怎么选，价格和营业时间等我补充。
```

如果已有项目，直接说「切换到社区面馆」，也可以给出已有项目文件夹的完整路径。每次新建时，如果没说明存放位置，AI 会先询问。新项目从[官方空模板](templates/project/)复制，同名目录不会被覆盖。你只需要维护自己的项目。

## 资料放在哪里

![系统架构：Engine 关联工作空间，Workspace 记录当前选择，Project 独立保存档案、知识、账号和作品](docs/images/architecture.png)

**引擎提供能力，工作空间组织项目，项目保存业务记忆。** 例如在客户工作空间中选中「社区面馆」后，默认只使用面馆的资料。「街角花店」的档案和经营记录保留在它自己的目录里。

```text
工作目录/
├── sourcefire-engine/                  引擎
│   ├── skills/                         技能说明
│   ├── templates/                      空白模板
│   ├── tools/                          初始化、检查和打包
│   └── .sf/config.json                 当前工作空间的位置
└── sourcefire-workspace/               工作空间
    ├── .sf/workspace.json              当前项目和账号选择
    └── projects/
        ├── 社区面馆/
        │   ├── project-info.md         核心事实
        │   ├── compliance.md           合规与授权
        │   ├── review.md               复盘与验证
        │   ├── profile/                主体档案与协作偏好
        │   ├── management/             经营与决策
        │   ├── knowledge/              知识、案例和参考
        │   ├── methods/                本项目认可的方法
        │   ├── assets/                 品牌与设计素材
        │   ├── output/                 选题、草稿与状态卡
        │   └── archive/                历史版本
        └── 街角花店/                    另一份独立项目
```

工作空间只负责组织项目。两个客户即使经营同类业务，也各自维护资料。同一品牌有多个账号时，可在项目内增加 `账号/<账号名>/`，分别记录人设、语气、作品和复盘。详见[项目说明](templates/project/README.md)。

项目隔离依靠目录、当前选择和技能读取规则。处理敏感项目时，请同时限制宿主工具的文件访问权限。不要把整个私人工作空间上传到公开仓库。

## 日常使用

以下示例可以在选定项目后直接发送给 AI。斜杠命令仅适用于已识别相应技能的工具。

| 想做什么 | 示例 |
| --- | --- |
| 更新档案 | `/sf-core-info 午餐新增了两种套餐。先核对我给的菜单，再更新产品资料。` |
| 准备选题 | `/sf-media-xuanti 围绕午休时间短，给我 5 个能在店内实拍的选题。` |
| 收集素材 | `/sf-media-biandao 选第 2 个，列出要问店长的问题，别替他写答案。` |
| 制作口播 | `/sf-media-wenan-richang 根据刚才的采访写一条 40 秒口播，标出待核实信息。` |
| 查看进度 | `/sf-media-loop 哪些内容还没复盘？下一条卡在哪里？` |
| 沉淀知识 | `/sf-know-zhishi 把这段摘录整理成概念卡，保留出处，先不写项目应用。` |
| 经营判断 | `/sf-biz-junshi 分析是否值得增加晚餐时段，先列缺少的经营数据。` |

### 一条内容如何完成复盘

1. **选题与建卡**。选题进入制作后，`sf-media-loop` 分配内容 ID，用状态卡关联脚本、剪辑方案、封面和后续数据。
2. **制作与发布**。`sf-media-fabu` 准备发布材料。确认实际发布后，再记录平台、时间和待复盘指针。生成发布包不会自动发到平台。
3. **回填与验证**。提供内容 ID、观察时长和平台数据，交给 `sf-media-review`。写回经验、更新状态卡并清除指针后，才算闭环。

待复盘内容有 1–2 条时会提醒。达到 3 条后暂停发号和推进新内容，先复盘到不足 3 条。缺少指针请回到发布流程补齐记录。详见[待复盘说明](templates/project/output/review_pending/_README.md)。

## 技能目录

共 32 个技能。拿不准用哪个时，从 [sf](skills/sf/SKILL.md) 开始。点击名称可查看具体输入、步骤和输出。

### 项目与知识

- [sf](skills/sf/SKILL.md) · 选择合适的技能
- [sf-core-info](skills/sf-core-info/SKILL.md) · 建档、关联项目与更新资料
- [sf-know-zhishi](skills/sf-know-zhishi/SKILL.md) · 整理来源与概念卡

### 选题与采访

- [sf-media-xuanti](skills/sf-media-xuanti/SKILL.md) · 日常选题
- [sf-media-xuanti-juzhen](skills/sf-media-xuanti-juzhen/SKILL.md) · 多维选题矩阵
- [sf-media-biandao](skills/sf-media-biandao/SKILL.md) · 综合采访
- [sf-media-biandao-gushi](skills/sf-media-biandao-gushi/SKILL.md) · 人物故事采访
- [sf-media-biandao-wenan](skills/sf-media-biandao-wenan/SKILL.md) · 产品卖点采访

### 写作与分析

- [sf-media-wenan-renshe](skills/sf-media-wenan-renshe/SKILL.md) · 人物故事口播
- [sf-media-wenan-richang](skills/sf-media-wenan-richang/SKILL.md) · 日常与产品口播
- [sf-media-xhs](skills/sf-media-xhs/SKILL.md) · 小红书笔记
- [sf-media-zhibo](skills/sf-media-zhibo/SKILL.md) · 直播脚本
- [sf-media-chaijie](skills/sf-media-chaijie/SKILL.md) · 分析参考作品
- [sf-media-fangxie](skills/sf-media-fangxie/SKILL.md) · 借鉴结构进行原创改写

### 制作与复盘

- [sf-media-loop](skills/sf-media-loop/SKILL.md) · 内容编号与进度
- [sf-media-jianji](skills/sf-media-jianji/SKILL.md) · 剪辑计划、字幕与素材清单
- [sf-media-fengmian](skills/sf-media-fengmian/SKILL.md) · 封面标题与排版
- [sf-media-fabu](skills/sf-media-fabu/SKILL.md) · 发布检查与归档
- [sf-media-review](skills/sf-media-review/SKILL.md) · 发布数据与经验回填

### 客户运营

- [sf-siyu-jieda](skills/sf-siyu-jieda/SKILL.md) · 咨询接待
- [sf-siyu-huashu](skills/sf-siyu-huashu/SKILL.md) · 成交沟通
- [sf-siyu-fuma](skills/sf-siyu-fuma/SKILL.md) · 复购与转介绍
- [sf-siyu-pyq](skills/sf-siyu-pyq/SKILL.md) · 朋友圈文案
- [sf-siyu-sop](skills/sf-siyu-sop/SKILL.md) · 运营流程
- [sf-siyu-fupan](skills/sf-siyu-fupan/SKILL.md) · 客户转化复盘

### 商业与设计

- [sf-biz-junshi](skills/sf-biz-junshi/SKILL.md) · 经营诊断
- [sf-biz-brand](skills/sf-biz-brand/SKILL.md) · 品牌定位与表达
- [sf-design](skills/sf-design/SKILL.md) · 选择设计方向
- [sf-design-logo](skills/sf-design-logo/SKILL.md) · 品牌标识
- [sf-design-icon](skills/sf-design-icon/SKILL.md) · 图标体系
- [sf-design-graphic](skills/sf-design-graphic/SKILL.md) · 平面物料
- [sf-design-interior](skills/sf-design-interior/SKILL.md) · 室内空间设计

## 命令行

喜欢用终端的用户可以在引擎根目录运行以下命令。工具使用 Python 3 标准库。路径相对于引擎根目录解析，含空格时请加引号。

**新建工作空间和第一个项目**

```bash
python3 tools/workspace.py init ../sourcefire-workspace
python3 tools/workspace.py create "社区面馆" --parent ../sourcefire-workspace/projects
python3 tools/workspace.py check
```

**关联已有工作空间并切换项目**

```bash
python3 tools/workspace.py link ../sourcefire-workspace
python3 tools/workspace.py select "社区面馆"
python3 tools/workspace.py check
```

`link` 接收包含 `projects/` 的工作空间目录。`select` 接收当前集合里的项目文件夹名。切换项目会清除上一个账号的选择。每个工作空间独立记住自己的选择。

## 迁移与备份

- **升级旧版**。备份后，标准布局可执行 `python3 tools/workspace.py upgrade`。它更新配置并补齐缺失的工作空间结构。旧版共享知识和经营资料需要先确认归属，再放入相应项目。详见[迁移说明](STRUCTURE.md)。
- **换电脑**。复制工作空间时包含隐藏的 `.sf/`，保留相对符号链接。重新下载引擎，执行 `link` 和 `check`。如果以前指定过外部项目集合，另行备份该目录并核对路径。
- **交接单个项目**。复制整个项目目录到目标工作空间的 `projects/`，核对授权范围及外部素材链接，再用 `select` 选中。无需交付其他客户的资料。
- **找不到项目**。先确认打开了正确的工作空间，再检查项目根目录是否有 `project-info.md` 或旧版 `项目信息.md`。不要在同名目录重复初始化。

## 吉祥物 BYTE

<img src="docs/images/byte/companion.gif" width="144" alt="BYTE 眨着眼睛，尾巴上的火苗轻轻跳动">

BYTE 是 SourceFire 的像素向导。它指向 `/sf`，提醒你从一个具体问题开始。尾巴上的火种代表每次实践留下的经验。把它写进项目，下一次就能接着用。

![BYTE 的六个动作，常驻、欢迎、指引、思考、学习和完成](docs/images/byte/preview.png)

| 素材 | 下载 |
| --- | --- |
| 常驻 | [透明 PNG](docs/images/byte/idle.png) · [SVG](docs/images/byte/idle.svg) · [动图](docs/images/byte/companion.gif) |
| 指引 | [透明 PNG](docs/images/byte/guide.png) · [SVG](docs/images/byte/guide.svg) · [启动横幅](docs/images/byte/start.gif) |

## 维护与许可

技能逻辑维护在 `skills/<技能名>/SKILL.md`。入口和资料边界见 [AGENTS.md](AGENTS.md) 与 [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md)。

运行 `python3 tools/test_workspace.py` 可在临时目录验证工作空间操作。运行 `python3 tools/build-workbuddy-package.py` 可在 `dist/` 生成 WorkBuddy 技能包。使用整包时从 `/sf` 进入，创建本地项目仍需访问引擎模板。

[Apache License 2.0](LICENSE)
