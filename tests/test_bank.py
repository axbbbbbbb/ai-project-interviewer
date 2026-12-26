import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/ai-project-interviewer/scripts"))
from render_bank import render


class BankTest(unittest.TestCase):
    def setUp(self):
        self.bank = json.loads((ROOT / "examples/bank.json").read_text(encoding="utf-8"))

    def test_demo(self):
        page, n, extra = render(self.bank)
        self.assertEqual((n, extra), (3, 6))
        self.assertEqual(page, (ROOT / "examples/demo.html").read_text(encoding="utf-8"))

    def test_escape(self):
        self.bank["questions"][0]["spoken"] = "</blockquote><script>alert(1)</script>"
        page = render(self.bank)[0]
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_missing_answer(self):
        del self.bank["questions"][0]["followups"][0]["answer"]
        with self.assertRaisesRegex(ValueError, "answer"):
            render(self.bank)

    def test_duplicate(self):
        self.bank["questions"].append(self.bank["questions"][0])
        with self.assertRaises(ValueError):
            render(self.bank)
