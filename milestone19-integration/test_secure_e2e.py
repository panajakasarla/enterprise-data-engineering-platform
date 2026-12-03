"""Exercise the real secure CLI and its publication subprocess."""
import json
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path


class SecureEndToEnd(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.source = root / 'private-input.csv'
        self.dest = root / 'curated.csv'
        self.contract = root / 'contract.json'
        self.source.write_text('id,amount\n1,secret-value\n')
        self.dest.write_text('previous')
        self.contract.write_text('{"columns": ["id", "amount"]}')

    def invoke(self, expected, status):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name('run_secure.py')), str(self.source), str(self.dest), str(self.contract), '--required', 'amount', '--key', 'id'], capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, expected)
        self.assertEqual(result.stderr, '')
        event = json.loads(result.stdout)
        self.assertEqual(set(event), {'run_id', 'event', 'exit_code', 'status', 'duration_ms'})
        self.assertEqual(event['exit_code'], expected)
        self.assertEqual(event['status'], status)
        self.assertEqual(event['event'], 'csv_publication')
        self.assertEqual(uuid.UUID(event['run_id']).version, 4)
        self.assertGreaterEqual(event['duration_ms'], 0)
        self.assertNotIn('secret-value', result.stdout)
        self.assertNotIn(str(self.source), result.stdout)

    def test_publish(self):
        self.invoke(0, 'published')
        self.assertEqual(self.dest.read_bytes(), self.source.read_bytes())

    def test_reject(self):
        self.source.write_text('id,amount\n1,secret-value\n1,20\n')
        self.invoke(1, 'rejected')
        self.assertEqual(self.dest.read_text(), 'previous')

    def test_missing_source(self):
        self.source.unlink()
        self.invoke(2, 'error')
        self.assertEqual(self.dest.read_text(), 'previous')

    def test_bad_contract(self):
        self.contract.write_text('[]')
        self.invoke(2, 'error')
        self.assertEqual(self.dest.read_text(), 'previous')
