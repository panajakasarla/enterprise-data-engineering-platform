import tempfile
import unittest
from pathlib import Path
from reconciliation_release_gate import run


class ReleaseGateTests(unittest.TestCase):
    def test_real_pipeline(self):
        self.assertEqual(run(), 0)

    def test_failed_producer(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'reconciliation_smoke.py').write_text('raise SystemExit(1)')
            (root / 'reconciliation_evidence_gate.py').write_text('raise SystemExit(0)')
            self.assertEqual(run(root), 1)

    def test_failed_validator(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'reconciliation_smoke.py').write_text('print("{}")')
            (root / 'reconciliation_evidence_gate.py').write_text('raise SystemExit(1)')
            self.assertEqual(run(root), 1)

    def test_producer_timeout(self):
        import subprocess
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'reconciliation_smoke.py').write_text('import time; time.sleep(5)')
            with self.assertRaises(subprocess.TimeoutExpired):
                run(root, timeout=0.1)

    def test_validator_timeout(self):
        import subprocess
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'reconciliation_smoke.py').write_text('print("{}")')
            (root / 'reconciliation_evidence_gate.py').write_text('import time; time.sleep(5)')
            with self.assertRaises(subprocess.TimeoutExpired):
                run(root, timeout=0.5)

    def test_cli_invalid_timeout(self):
        import subprocess
        import sys
        script = Path(__file__).with_name('reconciliation_release_gate.py')
        for value in ('0', '-1', 'nan', 'inf'):
            with self.subTest(value=value):
                result = subprocess.run([sys.executable, str(script), '--timeout', value], capture_output=True)
                self.assertEqual(result.returncode, 2)

    def test_cli_success(self):
        import subprocess
        import sys
        script = Path(__file__).with_name('reconciliation_release_gate.py')
        self.assertEqual(subprocess.run([sys.executable, str(script), '--timeout', '30']).returncode, 0)
