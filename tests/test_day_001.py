import subprocess
import sys
import unittest

class GreetingTest(unittest.TestCase):
    def test_greeting(self):
        result = subprocess.run(
            [sys.executable, "-m", "lantern.hello"],
            text=True, capture_output=True, check=True
        )
        self.assertEqual(result.stdout.splitlines(), [
            "Welcome to Lantern", "Ask a library question."
        ])
