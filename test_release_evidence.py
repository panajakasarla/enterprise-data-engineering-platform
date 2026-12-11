import subprocess
import tempfile
import unittest
from pathlib import Path
from release_evidence import collect


class EvidenceTests(unittest.TestCase):
    def test_real_process(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for code in (0, 7):
                (root / 'release_ci.py').write_text(f'raise SystemExit({code})')
                result = collect(root)
                self.assertEqual(result['exit_code'], code)
                self.assertEqual(result['status'], 'passed' if code == 0 else 'failed')
                self.assertGreaterEqual(result['duration_seconds'], 0)

    def test_timeout(self):
        def runner(*args, **kwargs):
            raise subprocess.TimeoutExpired(args[0], 660)
        self.assertEqual(collect('.', runner)['status'], 'timeout')

    def test_launch_error(self):
        def runner(*args, **kwargs):
            raise OSError('private path')
        result = collect('.', runner)
        self.assertEqual(result['status'], 'launch_error')
        self.assertNotIn('private path', str(result))
