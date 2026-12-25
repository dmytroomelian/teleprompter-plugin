import base64
import json
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "teleprompter-here"
TIME = ROOT / "skills/write-teleprompter-script/scripts/script_time.py"
OPEN = ROOT / "skills/open-teleprompter/scripts/open_reader.py"


class Scripts(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)

    def run_script(self, script, text, *args):
        source = self.dir / "script.txt"
        source.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
        return subprocess.run([sys.executable, str(script), str(source), *map(str, args)], capture_output=True, encoding="utf-8")

    def test_counts_spoken_words_only(self):
        out = self.run_script(TIME, "One two — three.\n\n[pause]\n\n[show the chart] Four", "--wpm", 60).stdout
        self.assertIn("Words: 4\n", out)
        self.assertIn("Time: 0:05 at 60", out)  # four words and a one-second pause

    def test_target(self):
        self.assertIn("Fits: yes", self.run_script(TIME, "word " * 140, "--target", 60).stdout)
        self.assertIn("Fits: no, cut about 140 words", self.run_script(TIME, "word " * 280, "--target", 60).stdout)
        self.assertIn("Fits: no, add about 70 words", self.run_script(TIME, "word " * 70, "--target", 60).stdout)

    def test_clear_errors(self):
        for text in ("", "[pause]", "— …", "你好，欢迎来到这里。", b"\xff\xfe\x00bad"):
            result = self.run_script(TIME, text)
            self.assertNotEqual(result.returncode, 0, text)
            self.assertNotIn("Traceback", result.stderr)
        for text in ("", "[ ]", "— …", b"\xff\xfe\x00bad", "word " * 8001):
            result = self.run_script(OPEN, text, "--print")
            self.assertNotEqual(result.returncode, 0, text[:20])
            self.assertNotIn("Traceback", result.stderr)
        self.assertNotEqual(self.run_script(TIME, "hi", "--wpm", 0).returncode, 0)

    def test_link_holds_the_exact_script(self):
        text = "Héllo there, it's “me”.\n\n[pause]\n\n</script><b>Second</b> part 你好 & done? #1"
        result = self.run_script(OPEN, text + "\n", "--print", "--title", "Mine & yours", "--wpm", 150)
        page, _, code = result.stdout.strip().partition("#")
        self.assertEqual(page, "https://teleprompter.here/read")
        self.assertRegex(code, r"^[A-Za-z0-9_-]+$")
        data = json.loads(zlib.decompress(base64.urlsafe_b64decode(code + "=" * (-len(code) % 4)), -15))
        self.assertEqual(data, {"t": "Mine & yours", "w": 150, "s": text})

    def test_server_is_the_same_in_both_files(self):
        claude = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]
        portable = json.loads((ROOT / "mcp.json").read_text(encoding="utf-8"))["mcpServers"]
        self.assertEqual({k: v["url"] for k, v in claude.items()}, {k: v["url"] for k, v in portable.items()})

    def test_manifests_agree(self):
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        portable = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        for key in ("name", "version", "description", "author", "homepage", "license", "keywords"):
            self.assertEqual(claude[key], portable[key], key)
        listing = portable["extensions"]["com.openai"]["interface"]
        self.assertLessEqual(len(listing["displayName"]), 30)
        self.assertLessEqual(len(listing["shortDescription"]), 30)
        self.assertTrue(all(len(p) <= 128 for p in listing["defaultPrompt"]))
        cases = portable["extensions"]["com.openai"]["review"]["test_cases"]
        self.assertEqual((len(cases["positive"]), len(cases["negative"])), (5, 3))


if __name__ == "__main__":
    unittest.main()
