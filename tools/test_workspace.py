import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class WorkspaceTest(unittest.TestCase):
    def test_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "framework"
            src = Path(__file__).resolve().parents[1]
            shutil.copytree(src / "templates", root / "templates")
            (root / "tools").mkdir()
            shutil.copy2(src / "tools/workspace.py", root / "tools")
            config = root / ".sf/config.json"
            workspace = Path(tmp) / "user data"

            def call(*args, ok=True):
                result = subprocess.run([sys.executable, root / "tools/workspace.py", *args],
                                        capture_output=True)
                self.assertEqual(result.returncode == 0, ok, result.stderr)

            call("init", root / "bad", ok=False)
            call("init", workspace)
            call("init", workspace, ok=False)
            pool = workspace / "projects"
            call("create", "A", ok=False)
            call("create", "../bad", "--parent", pool, ok=False)
            call("create", "A", "--parent", pool)
            info = pool / "A/project-info.md"
            info.write_text("original")
            call("create", "A", "--parent", pool, ok=False)
            call("create", "B", "--parent", pool)
            call("select", "A")
            self.assertEqual(json.loads(config.read_text())["active_project"], "A")
            config.write_text(json.dumps({"projects_root":str(pool), "language":"zh-CN"}))
            call("upgrade")
            self.assertEqual(json.loads(config.read_text())["language"], "zh-CN")
            call("link", workspace)
            call("check")
            self.assertEqual(info.read_text(), "original")
            self.assertTrue((pool / "B/output/review_pending").is_dir())
            self.assertFalse((root / "knowledge").exists())


if __name__ == "__main__":
    unittest.main()
