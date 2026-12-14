"""Exercise the producer/verifier contract with real subprocesses."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from release_artifact import run

ROOT = Path(__file__).resolve().parent


class ReleaseEvidenceIntegrationTests(unittest.TestCase):
    def exercise(self, script, producer_code, verifier_code, timeout=5):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'release_ci.py').write_text(script, encoding='utf-8')
            report = root / 'reports' / 'release.json'
            self.assertEqual(run(root, report, timeout=timeout), producer_code)
            result = subprocess.run(
                [sys.executable, str(ROOT / 'verify_release_report.py'), str(report)],
                capture_output=True, timeout=5,
            )
            self.assertEqual(result.returncode, verifier_code)

    def test_pass(self):
        self.exercise('raise SystemExit(0)', 0, 0)

    def test_failure(self):
        self.exercise('raise SystemExit(7)', 1, 1)

    def test_timeout(self):
        self.exercise('import time; time.sleep(10)', 1, 1, timeout=0.2)
