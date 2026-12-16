from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class CommandTests(unittest.TestCase):
    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(ROOT / "uptime.py"), str(path)],
            capture_output=True, text=True, encoding="utf-8",
        )

    def run_csv(self, content):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "events.csv"
            path.write_text(content, encoding="utf-8")
            return self.run_cli(path)

    def test_example(self):
        result = self.run_cli(ROOT / "sample.csv")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Bench-01: 75 minutes\nBench-02: 55 minutes", result.stdout)
        self.assertIn("Bench-01 / power supply: 2 incidents", result.stdout)

    def test_blank_report(self):
        result = self.run_csv("equipment,fault,minutes\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("No incidents recorded.", result.stdout)

    def test_wrong_header(self):
        result = self.run_csv("minutes,fault,equipment\n")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Expected CSV header", result.stderr)

    def test_invalid_rows(self):
        for row in ["Bench-01,power,-4", "Bench-01,power,0", "Bench-01,power,8,extra"]:
            with self.subTest(row=row):
                result = self.run_csv(f"equipment,fault,minutes\n{row}\n")
                self.assertEqual(result.returncode, 2)
                self.assertIn("Line 2:", result.stderr)
                self.assertEqual(result.stdout, "")
