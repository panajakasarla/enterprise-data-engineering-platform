import json
import tempfile
import unittest
from pathlib import Path
from release_artifact import run


class ArtifactTests(unittest.TestCase):
    def check(self, source, expected, timeout=5):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'release_ci.py').write_text(source)
            output = root / 'reports' / 'release.json'
            self.assertEqual(run(root, output, timeout), int(expected != 'passed'))
            report = json.loads(output.read_text())
            self.assertEqual(report['status'], expected)
            self.assertEqual(report['schema_version'], 1)
            self.assertNotIn('private-marker', output.read_text())

    def test_success(self):
        self.check("print('private-marker')", 'passed')

    def test_failure(self):
        self.check('raise SystemExit(7)', 'failed')

    def test_timeout(self):
        self.check('import time; time.sleep(5)', 'timeout', .1)
