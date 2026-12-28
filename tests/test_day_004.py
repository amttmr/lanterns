import subprocess
import sys
import unittest


def run_preview(question):
    result = subprocess.run(
        [sys.executable, "-m", "lantern.validation_preview", question],
        capture_output=True, text=True, check=True,
    )
    return result.stdout.splitlines()


class ValidationPreviewTest(unittest.TestCase):
    def test_blank_question(self):
        for question in ("", "   ", " \t "):
            with self.subTest(question=question):
                self.assertEqual(run_preview(question), ["Please enter a question."])

    def test_library_question(self):
        self.assertEqual(run_preview("  Books Due?  "), ["Ready to search"])

    def test_outer_spaces_do_not_count(self):
        question = "  " + "a" * 499 + "  "
        self.assertEqual(run_preview(question), ["Ready to search"])

    def test_exactly_500_characters(self):
        self.assertEqual(run_preview("a" * 500), ["Ready to search"])

    def test_501_characters(self):
        self.assertEqual(
            run_preview("a" * 501),
            ["Please enter a question of 500 characters or fewer."],
        )
