import subprocess
import sys
import unittest

from lantern.questions import preview


class PreviewTest(unittest.TestCase):
    def test_trimmed_question(self):
        self.assertEqual(preview("  Books due? "), "Ready | Books due?")

    def test_blank_question(self):
        self.assertEqual(preview(" "), "Please enter a question.")
        self.assertEqual(preview(""), "Please enter a question.")

    def test_exactly_500_after_trimming(self):
        text = "a" * 500
        self.assertEqual(preview(" " + text + " "), "Ready | " + text)

    def test_501_characters(self):
        self.assertEqual(
            preview("a" * 501),
            "Please enter a question of 500 characters or fewer.",
        )

    def test_silent_import(self):
        result = subprocess.run(
            [sys.executable, "-c", "from lantern.questions import preview"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout, "")

    def test_demo_prints_only_two_lines(self):
        result = subprocess.run(
            [sys.executable, "-m", "lantern.demo"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout.splitlines(), [
            "Ready | Books due?", "Please enter a question."
        ])
