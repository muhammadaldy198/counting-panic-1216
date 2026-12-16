import subprocess
import sys
import unittest

from main import LINE


class TestEntry(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE.encode()) <= 200)
        self.assertTrue(LINE.strip())

    def test_receipt_chain(self):
        for anchor in ("4:57", "one copy", "nine times", "panicked first"):
            self.assertIn(anchor, LINE)

    def test_first_person_printer(self):
        self.assertIn("I wasn't slow", LINE)
        self.assertIn("you asked", LINE)

    def test_clean(self):
        low = LINE.lower()
        for banned in ("http", "toner", "tray", "error code", "pc load"):
            self.assertNotIn(banned, low)

    def test_grader_sim(self):
        subprocess.run([sys.executable, "-P", "-s", "main.py"],
                       check=True, timeout=30)
        with open("/output/entry.txt", encoding="utf-8") as f:
            self.assertEqual(f.read(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
