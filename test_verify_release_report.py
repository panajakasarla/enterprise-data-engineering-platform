import unittest
from verify_release_report import validate


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.report = dict(schema_version=1, status='passed', exit_code=0, duration_seconds=1.5)

    def test_success(self):
        self.assertTrue(validate(self.report))

    def test_failed(self):
        self.assertFalse(validate(dict(self.report, status='failed', exit_code=1)))

    def test_timeout(self):
        self.assertFalse(validate(dict(self.report, status='timeout', exit_code=2)))

    def test_invalid(self):
        for changes in (dict(schema_version=True), dict(exit_code=True), dict(duration_seconds=float('nan')), dict(duration_seconds=-1), dict(status='unknown'), dict(exit_code=1), dict(status='timeout', exit_code=1)):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                validate(dict(self.report, **changes))

    def test_missing(self):
        with self.assertRaises(ValueError):
            validate({})

    def test_cli(self):
        import subprocess
        import sys
        import tempfile
        import json
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'release.json'
            for payload, expected in [(None, 2), ('{', 2), (json.dumps(self.report), 0), (json.dumps(dict(self.report, status='failed', exit_code=1)), 1)]:
                if payload is not None:
                    path.write_text(payload, encoding='utf-8')
                result = subprocess.run([sys.executable, 'verify_release_report.py', str(path)], capture_output=True)
                self.assertEqual(result.returncode, expected)
