import subprocess
import sys
import unittest
from pathlib import Path


def estimate(*options):
    script = Path(__file__).with_name("filament.py")
    return subprocess.run(
        [sys.executable, str(script), "125", "20", *options],
        capture_output=True, text=True,
    )


class CommandTests(unittest.TestCase):
    def test_batch(self):
        result = estimate("--copies", "3", "--waste", "20")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "9.00")

    def test_bad_options(self):
        for flag, value in [("--copies", "0"), ("--waste", "nan"), ("--waste", "-1")]:
            with self.subTest(flag=flag, value=value):
                self.assertEqual(estimate(flag, value).returncode, 2)
