import subprocess
import sys
import unittest


def run_preview(question=None):
    command = [sys.executable, "-m", "lantern.text_preview"]
    if question is not None:
        command.append(question)
    result = subprocess.run(
        command,
        capture_output=True, text=True, check=True,
    )
    return result.stdout.splitlines()


class TextPreviewTest(unittest.TestCase):
    def test_original_display_and_key(self):
        self.assertEqual(run_preview(), [
            "Original = '  Books Due?  '",
            "Display = 'Books Due?'",
            "Search key = 'books due?'",
            "Key length = 10",
        ])

    def test_different_capitalization_matches(self):
        self.assertEqual(run_preview("books due?"), [
            "Original = 'books due?'",
            "Display = 'books due?'",
            "Search key = 'books due?'",
            "Key length = 10",
        ])

    def test_spaces_only(self):
        self.assertEqual(run_preview("   "), [
            "Original = '   '",
            "Display = ''",
            "Search key = ''",
            "Key length = 0",
        ])
