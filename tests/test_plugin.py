import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from urllib.parse import unquote

REPO = Path(__file__).resolve().parent.parent
PLUGIN = REPO / "teleprompter-here"


def load(path):
    return json.loads((REPO / path).read_text(encoding="utf-8"))


class Plugin(unittest.TestCase):
    def test_manifests_agree(self):
        claude, openai = load("teleprompter-here/.claude-plugin/plugin.json"), load("openai/plugin.json")
        for key in ("name", "version", "description", "author", "homepage", "license", "keywords"):
            self.assertEqual(claude[key], openai[key], key)
        servers = [{name: s["url"] for name, s in load(p)["mcpServers"].items()} for p in ("teleprompter-here/.mcp.json", "openai/mcp.json")]
        self.assertEqual(*servers)

    def test_openai_listing_limits(self):
        openai = load("openai/plugin.json")["extensions"]["com.openai"]
        self.assertLessEqual(len(openai["interface"]["displayName"]), 30)
        self.assertLessEqual(len(openai["interface"]["shortDescription"]), 30)
        self.assertTrue(all(len(p) <= 128 for p in openai["interface"]["defaultPrompt"]))
        cases = openai["review"]["test_cases"]
        self.assertEqual((len(cases["positive"]), len(cases["negative"])), (5, 3))

    def test_plugin_folder_holds_no_programs(self):
        for file in PLUGIN.rglob("*"):
            if file.is_file():
                self.assertIn(file.suffix, {".md", ".json", ".png", ""}, file)
                self.assertFalse(file.read_bytes().startswith(b"#!"), file)

    def test_the_terminal_command_builds_the_right_address(self):
        text = (PLUGIN / "skills/open-teleprompter/SKILL.md").read_text(encoding="utf-8")
        code = re.search(r"python3 -c '(.+)' script\.txt", text)[1].replace("webbrowser.open(", "print(")
        script = "Héllo “you” & me #1?\n\n[pause]\n\n100% done: 你好"
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "script.txt"
            file.write_text(script, encoding="utf-8")
            link = subprocess.run([sys.executable, "-c", code, str(file)], capture_output=True, encoding="utf-8", check=True).stdout.strip()
        page, code = link.split("#text=")
        self.assertEqual(page, "https://teleprompter.here/read")
        self.assertEqual(unquote(code), script)

    def test_openai_package(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "p.zip"
            subprocess.run(["sh", str(REPO / "openai/pack.sh"), str(out)], check=True)
            names = set(zipfile.ZipFile(out).namelist())
        self.assertEqual(names, {"plugin.json", "mcp.json", "README.md", "LICENSE", "assets/icon.png", "skills/open-teleprompter/SKILL.md", "skills/write-teleprompter-script/SKILL.md"})


if __name__ == "__main__":
    unittest.main()
