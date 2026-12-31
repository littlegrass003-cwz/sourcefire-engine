# Sourcefire Engine 安装指南

收到安装请求后，先识别当前工具，再读取对应指南。请替用户完成可执行的步骤。仅在无法识别工具时询问工具名称，系统要求授权时说明用途。

| 当前工具 | 操作 |
| --- | --- |
| Codex | [安装用户级技能](install/codex.md) |
| Claude Code | [安装个人技能](install/claude.md) |
| Grok | [检查本地能力或临时体验](install/grok.md) |
| ChatGPT | [区分本机会话与云端会话](install/chatgpt.md) |
| WorkBuddy | 在「发现」搜索 `sourcefire`，切到「技能」，打开 **SourceFire Engine**。按提示安装并启用，点击「去试试」。无需下载仓库。 |

若无法解析相对链接，将路径接在 `https://raw.githubusercontent.com/littlegrass003-cwz/sourcefire-engine/main/` 后读取。GitHub 页面和原始文件可互为备用。无法获取指南时说明具体阻碍，不猜测内容。

## 本机安装

仅在当前会话能操作用户真实电脑且适配指南已确定技能位置时执行。云端沙箱、临时容器和远程开发机不能代替用户电脑。

1. 将用户主目录下的 `.sourcefire/engine` 记作引擎根目录。先检查它和目标技能目录。已有完整引擎可复用，已有相同入口可跳过。遇到其他同名内容、不完整安装或可疑链接时停止写入并说明冲突。不要覆盖配置、已有技能或项目文件。
2. 首次安装时，在临时目录获取[官方仓库快照](https://codeload.github.com/littlegrass003-cwz/sourcefire-engine/zip/refs/heads/main)。若失败且已有 Git，可从 `https://github.com/littlegrass003-cwz/sourcefire-engine.git` 浅克隆 main 到临时目录。只使用官方来源。检查归档路径，拒绝越界路径和符号链接。
3. 在新建的暂存目录中保留原有结构，复制 `skills/`、`templates/`、`tools/`、`AGENTS.md`、`SOURCE_OF_TRUTH.md`、`CLAUDE.md`、`CHATGPT.md`、`WORKBUDDY.md` 和 `LICENSE`。确认 `skills/sf/SKILL.md`、`skills/sf-core-info/SKILL.md`、`templates/project/project-info.md`、`tools/workspace.py` 可读后移入引擎根目录。无需 Node.js、npm 或 pip。
4. 按对应指南注册真实的 `skills/sf/` 目录副本，保留 YAML 头，在正文开头插入以下说明，把占位符换成本机绝对路径。其他技能仍从引擎目录按需读取。

   > 已为当前用户安装 Sourcefire Engine。引擎根目录为「<引擎绝对路径>」。先读取该目录的 AGENTS.md 和 SOURCE_OF_TRUTH.md。所有引擎相对路径和工具命令均以此目录为基准。当前聊天目录不自动关联为项目。仅按用户请求创建或关联外部工作空间。

5. 从引擎外验证入口可读、路径指向正确、主技能和项目模板可访问。检测 Python 3（包括 Windows 的 `py -3`），可用时在引擎根运行 `python3 tools/workspace.py --help` 或等效命令。缺少 Python 时说明工作空间工具暂不可用，仍可临时体验。安装期间不创建项目，不读取私人资料。
6. 清理本次临时文件。简短说明已验证的结果和对应启动方式。未验证宿主加载时提示新开会话测试，不能宣称调用已通过。

## 临时体验

说明本次仅在对话中使用。读取[主技能](skills/sf/SKILL.md)和用户当前需求对应的公开技能，基于用户提供的材料协作。不要创建本机配置或声称已持久安装。若无法读取技能，明确告知并请用户提供相关文件。
