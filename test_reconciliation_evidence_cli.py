import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class EvidenceCLITests(unittest.TestCase):
    def gate(self, payload):
        return subprocess.run([sys.executable, str(ROOT / 'reconciliation_evidence_gate.py')], input=payload, text=True, capture_output=True, timeout=10)

    def test_real_smoke(self):
        smoke = subprocess.run([sys.executable, str(ROOT / 'reconciliation_smoke.py')], text=True, capture_output=True, check=True, timeout=10)
        self.assertEqual(self.gate(smoke.stdout).returncode, 0)

    def test_invalid_json(self):
        self.assertEqual(self.gate('{').returncode, 1)

    def test_empty_evidence(self):
        self.assertEqual(self.gate('').returncode, 1)
