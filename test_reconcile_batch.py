import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name('reconcile_batch.py')


class ReconcileTests(unittest.TestCase):
    def check(self, source, target, expected):
        with tempfile.TemporaryDirectory() as directory:
            a, b = Path(directory)/'a.csv', Path(directory)/'b.csv'
            a.write_bytes(source)
            if target is not None:
                b.write_bytes(target)
            result = subprocess.run([sys.executable, str(SCRIPT), str(a), str(b)],
                                    capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, expected)
            self.assertNotIn('secret-value', result.stdout + result.stderr)
            return json.loads(result.stdout)

    def test_equal(self):
        data = b'id,value\n1,"hello\nworld"\n'
        self.assertEqual(self.check(data, data, 0)['source_rows'], 1)

    def test_changed_value(self):
        self.assertFalse(self.check(b'id,value\n1,secret-value\n', b'id,value\n1,other\n', 1)['bytes_match'])

    def test_missing_row(self):
        self.assertEqual(self.check(b'id\n1\n2\n', b'id\n1\n', 1)['published_rows'], 1)

    def test_malformed(self):
        self.check(b'id,value\n1\n', b'id,value\n1,2\n', 2)

    def test_missing_file(self):
        self.check(b'id\n1\n', None, 2)


if __name__ == '__main__':
    unittest.main()
