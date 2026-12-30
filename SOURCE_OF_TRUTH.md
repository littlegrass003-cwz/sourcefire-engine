# Source of Truth

SourceFire stores private projects outside this public framework.

## Authority Order

When files conflict, use this order:

1. `SOURCE_OF_TRUTH.md` and `AGENTS.md`
2. `skills/*/SKILL.md`
3. Project files under `<PROJECTS_ROOT>/<project>/`
4. Global knowledge files under `knowledge/`

Long-term skill logic is maintained only in `skills/*/SKILL.md`. The old `_prompts源/` prompt backups have been archived out of the tree (to git-ignored scratch) and are no longer authoritative.

## Private Assets

The following paths are private and must not be copied into a public repository:

- `<PROJECTS_ROOT>/`（all real projects — never copy any of them to public）
- `knowledge/reference/aidemeng/_source.xlsx`（original book spreadsheet — kept local; the derived Markdown template library IS public）
- Any real customer data, member data, live-stream transcripts, business model files, pricing strategy, private testimonials, or published drafts tied to real clients.

Note: the `aidemeng` Markdown template library (索引.md + 人设/流量/涨粉/变现.md) is a de-identified 361-template structure library and IS cleared for the public framework. Only the raw `_source.xlsx` stays private.

## Public Framework Boundary

The public framework may contain only:

- System structure and workflow documentation
- Empty project templates
- Demo projects with fake names and fake data
- Sanitized `sf-*` skill instructions
- Generic knowledge-card templates

The public framework must not contain any real project/client/person name, real pricing, real business strategy, real account data, or real customer evidence.

## Maintenance Rule

**调用前先检查项目关联**。先定位用户打开的框架根目录（含 AGENTS.md 和 skills/sf/），读取其 `.sf/config.json`，按 `skills/sf-core-info/SKILL.md` 的「项目关联」节检查并复用当前项目，再执行本技能。已配置项目集合但未选中项目时，优先从该集合选择。没有集合时询问已有项目地址或新建位置和名称。仅执行该节，不触发建档访谈。

The public repository is sourcefire-framework. Keep real projects outside it. Git also ignores local configuration and legacy project directories.

- Only the framework itself ships publicly: `skills/`, de-identified `knowledge/`, the empty `projects/_template/`, and the entry/doc files.
- **Before every push, run `git status` and confirm the staged file list contains no real project or private data.** The skills, knowledge cards, templates, and docs have already been de-identified (no real client names).

全局知识库兼容旧目录。框架内没有 `knowledge/` 时使用已有的 `知识库/`，不另建副本。项目专属知识始终留在外部项目中。
