import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from reconcile_batch import reconcile
from reconciliation_report import validate


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.report = dict(source_rows=2, published_rows=2, bytes_match=True, passed=True)

    def test_pass(self):
        self.assertTrue(validate(self.report))

    def test_mismatch(self):
        self.assertFalse(validate(dict(self.report, bytes_match=False, passed=False)))

    def test_forged_status(self):
        with self.assertRaises(ValueError):
            validate(dict(self.report, bytes_match=False))

    def test_boolean_count(self):
        with self.assertRaises(ValueError):
            validate(dict(self.report, source_rows=True))

    def test_impossible_counts(self):
        with self.assertRaises(ValueError):
            validate(dict(self.report, source_rows=3, passed=False))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, target, evidence = (Path(tmp) / x for x in ('a.csv', 'b.csv', 'report.json'))
            source.write_text('id\n1\n')
            for data, expected in [('id\n1\n', 0), ('id\n2\n', 1)]:
                target.write_text(data)
                evidence.write_text(json.dumps(reconcile(source, target)))
                self.assertEqual(subprocess.run([sys.executable, 'reconciliation_report.py', str(evidence)], capture_output=True).returncode, expected)
            evidence.write_text('{')
            self.assertEqual(subprocess.run([sys.executable, 'reconciliation_report.py', str(evidence)], capture_output=True).returncode, 2)
