import contextlib
import io
import json
import unittest
from unittest.mock import patch
import reconciliation_smoke


class SmokeTests(unittest.TestCase):
    def test_real_snapshots(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(reconciliation_smoke.main(), 0)
        report = json.loads(output.getvalue())
        self.assertTrue(report['passed'])
        self.assertNotIn('alpha', output.getvalue())

    def test_false_positive_fails_gate(self):
        with patch('reconciliation_smoke.reconcile', return_value={
            'passed': True, 'source_rows': 2, 'published_rows': 2, 'bytes_match': True
        }), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(reconciliation_smoke.main(), 1)
