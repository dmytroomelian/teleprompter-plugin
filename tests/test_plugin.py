import json
import re
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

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

    def test_reader_fallback_uses_a_plain_link(self):
        text = (PLUGIN / "skills/open-teleprompter/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("[the teleprompter](https://teleprompter.here/read)", text)
        self.assertIn("paste the script", text)
        self.assertIn("Read it", text)
        self.assertNotIn("#text=", text)

    def test_directory_docs_have_no_shell_or_install_commands(self):
        commands = re.compile(r"python3?\s+-c\b|/plugin install\b|(?:claude|codex) plugin (?:add|install|marketplace)\b")
        for file in PLUGIN.rglob("*.md"):
            with self.subTest(path=file):
                self.assertNotRegex(file.read_text(encoding="utf-8"), commands)

    def test_openai_package(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "p.zip"
            subprocess.run(["sh", str(REPO / "openai/pack.sh"), str(out)], check=True)
            names = set(zipfile.ZipFile(out).namelist())
        self.assertEqual(names, {"plugin.json", "mcp.json", "LICENSE", "assets/icon.png", "skills/open-teleprompter/SKILL.md", "skills/write-teleprompter-script/SKILL.md"})


if __name__ == "__main__":
    unittest.main()
