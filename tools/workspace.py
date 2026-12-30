"""Create or link external workspaces without merging existing projects."""
import argparse
import json
import os
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "templates"
CONFIG = ROOT / ".sf/config.json"


def external(value):
    p = (ROOT / Path(value).expanduser()).resolve()
    if p == ROOT or ROOT in p.parents or p in ROOT.parents:
        raise ValueError("Choose an independent directory outside sourcefire-engine")
    return p


def child(parent, name):
    if not isinstance(name, str) or not name or name.startswith(".") or name == "_template" or "/" in name or "\\" in name:
        raise ValueError("Expected a single directory name")
    target = parent / name
    if target.is_symlink():
        raise ValueError("Refusing linked directory")
    return target


def valid(p):
    return p.is_dir() and any(f.is_file() and f.resolve().parent == p for f in
        [p / "project-info.md", *p.glob("*项目信息*.md")])


def save(cfg, path=CONFIG):
    path.parent.mkdir(exist_ok=True)
    if path.parent.is_symlink() or path.is_symlink():
        raise ValueError("Refusing linked configuration")
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(f.name, path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["init", "link", "check", "create", "select", "upgrade"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("--parent", help="Explicit project collection for create")
    args = parser.parse_args()
    cfg = json.loads(CONFIG.read_text()) if CONFIG.exists() else {}
    if not isinstance(cfg, dict) or cfg.get("version", 1) not in (1, 2, 3):
        parser.error("Unknown config format")
    action = args.action
    if action in ("init", "link"):
        if not args.value:
            parser.error("Workspace path required")
        w = external(args.value)
        if action == "init":
            shutil.copytree(T / "workspace", w)
        cfg = {k:v for k,v in cfg.items() if k not in ("projects_root","active_project","active_account")}
    elif cfg.get("workspace_root"):
        w = external(cfg["workspace_root"])
    elif cfg.get("projects_root") and external(cfg["projects_root"]).name == "projects":
        w = external(cfg["projects_root"]).parent
    else:
        parser.error("Use init or link with an explicit workspace path")
    projects = child(w, "projects")
    if not projects.is_dir():
        parser.error("Missing projects directory")
    state = w / ".sf/workspace.json"
    if state.parent.is_symlink() or state.is_symlink():
        parser.error("Refusing linked workspace state")
    fields = ("projects_root", "active_project", "active_account")
    local = json.loads(state.read_text()) if state.exists() else {}
    if not isinstance(local, dict) or local.get("version", 3) != 3:
        parser.error("Unknown workspace state")
    for key in fields:
        if key in local:
            cfg[key] = local[key]
    pool = external(args.parent or cfg.get("projects_root", str(projects)))
    if args.parent and action != "create":
        parser.error("--parent only applies to create")
    if pool == w or (w in pool.parents and pool != projects):
        parser.error("Choose a separate project collection")
    if action == "create":
        if not args.parent:
            parser.error("Confirm the location and specify --parent")
        p = child(pool, args.value)
        if any(valid(x) for x in [pool,*pool.parents]):
            parser.error("Choose a separate project collection")
        template = T / "project"
        for item in ("project-info.md", "review.md", "compliance.md", "output/review_pending"):
            if not (template / item).exists():
                parser.error("Incomplete project template")
        shutil.copytree(template, p)
    if action in ("create","select"):
        if not valid(child(pool,args.value)):
            parser.error("No project file")
        cfg["active_project"] = args.value
        cfg.pop("active_account",None)
    if not pool.is_dir():
        parser.error("Missing project collection")
    if cfg.get("active_project"):
        p = child(pool,cfg["active_project"])
        if not valid(p):
            parser.error("Invalid active project")
        if cfg.get("active_account") and not child(child(p,"账号"),cfg["active_account"]).is_dir():
            parser.error("Invalid active account")
    if action == "upgrade":
        if pool != projects:
            parser.error("Check custom project collection manually")
        for p in (T/"workspace").iterdir():
            dest = child(w,p.name)
            if dest.is_dir() and p.is_dir():
                for sub in p.iterdir():
                    if sub.is_dir() and not child(dest,sub.name).exists():
                        shutil.copytree(sub,dest/sub.name)
            if not dest.exists():
                if p.is_dir():
                    shutil.copytree(p,dest)
                else:
                    shutil.copy2(p,dest)
    if action != "check":
        cfg.update(version=3,workspace_root=os.path.relpath(w, ROOT))
        if pool == projects:
            cfg.pop("projects_root",None)
        else:
            cfg["projects_root"] = str(pool)
        local["version"] = 3
        for key in fields:
            local.pop(key, None)
            if key in cfg:
                local[key] = cfg.pop(key)
        save(local, state)
        save(cfg)
    print("Workspace:", w, "Projects:",pool)

if __name__ == "__main__":
    main()
