"""Tests for the Wrong Century entry program (unittest, no deps)."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXPECTED = (
    "Sorry, wrong century. I lent $50 due back in 2026; landing in 1526 "
    "means 500 years of interest, so I technically just bought Portugal."
)


def _load_main():
    spec = importlib.util.spec_from_file_location(
        "entry_main", os.path.join(REPO_ROOT, "main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestEntry(unittest.TestCase):
    def test_exact_entry_text(self):
        self.assertEqual(_load_main().ENTRY, EXPECTED)

    def test_gate_including_newline(self):
        entry = _load_main().ENTRY
        self.assertTrue(1 <= len(entry) <= 140)
        self.assertLessEqual(len(entry + "\n"), 140)
        self.assertEqual(len(entry), 134)
        self.assertNotIn("\n", entry)
        entry.encode("utf-8")

    def test_required_beats(self):
        entry = _load_main().ENTRY
        # Excuse format, named stake, concrete money flow, punchline.
        self.assertTrue(entry.startswith("Sorry, wrong century."))
        self.assertIn("$50", entry)
        self.assertIn("lent", entry)
        self.assertIn("due back in 2026", entry)
        self.assertIn("1526", entry)
        self.assertIn("500 years of interest", entry)
        self.assertTrue(entry.endswith("bought Portugal."))
        # No autocorrect angle (the rival's generic tech pun).
        self.assertNotIn("autocorrect", entry.lower())

    def test_program_writes_output_file(self):
        module = _load_main()
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "output", "entry.txt")
            module.OUTPUT_PATH = out
            module.main()
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), EXPECTED + "\n")

    def test_program_runs_as_script(self):
        result = subprocess.run(
            [sys.executable, os.path.join(REPO_ROOT, "main.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        with open("/output/entry.txt", encoding="utf-8") as fh:
            self.assertEqual(fh.read(), EXPECTED + "\n")


if __name__ == "__main__":
    unittest.main()
