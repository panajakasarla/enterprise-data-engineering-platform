import unittest
from reconciliation_evidence_gate import check


class GateTests(unittest.TestCase):
    def setUp(self):
        self.good = dict(source_rows=2, published_rows=2, bytes_match=True, passed=True)
        self.bad = dict(self.good, bytes_match=False, passed=False)
        self.report = dict(passed=True, matching=self.good, changed=self.bad)

    def test_valid(self):
        self.assertTrue(check(self.report))

    def test_false_positive(self):
        self.report['changed'] = self.good
        self.assertFalse(check(self.report))

    def test_missing(self):
        del self.report['matching']
        self.assertFalse(check(self.report))

    def test_wrong_count(self):
        self.good.update(source_rows=3, published_rows=3)
        self.assertFalse(check(self.report))
