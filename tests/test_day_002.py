import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class QueuePreviewTest(unittest.TestCase):
    def test_two_runs_show_the_same_counts(self):
        for _ in range(2):
            result = subprocess.run(
                [sys.executable, "-m", "lantern.queue_preview"],
                text=True, capture_output=True, check=True,
            )
            self.assertEqual(result.stdout.splitlines(), [
                "North desk | 2 at start | 1 new | 3 waiting"
            ])

    def test_text_count_fails_before_printing(self):
        source = Path("lantern/queue_preview.py").read_text(encoding="utf-8")
        with TemporaryDirectory() as folder:
            copy = Path(folder) / "queue_preview.py"
            copy.write_text(
                source.replace("starting = 2", "starting = '2'", 1),
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, str(copy)], text=True, capture_output=True,
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("TypeError", result.stderr)
        self.assertEqual(result.stdout, "")
