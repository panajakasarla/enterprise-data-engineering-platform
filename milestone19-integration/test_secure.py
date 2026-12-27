import subprocess
import unittest
from unittest.mock import patch
from run_secure import execute


class SecureTests(unittest.TestCase):
    @patch('run_secure.subprocess.run')
    def test_codes(self, run):
        for code, status in [(0,'published'), (1,'rejected'), (2,'error'), (-9,'error')]:
            run.return_value.returncode = code
            event = execute(['private.csv'])
            self.assertEqual(event['status'], status)
            self.assertEqual(event['exit_code'], code if code >= 0 else 2)
            self.assertNotIn('private', str(event))
        self.assertEqual(run.call_args.kwargs['stdout'], subprocess.DEVNULL)
        self.assertEqual(run.call_args.kwargs['stderr'], subprocess.DEVNULL)

    @patch('run_secure.subprocess.run', side_effect=subprocess.TimeoutExpired('private', 1))
    def test_timeout(self, run):
        self.assertEqual(execute([], timeout=1)['exit_code'], 2)
        self.assertEqual(run.call_args.kwargs['timeout'], 1)

    @patch('run_secure.subprocess.run', side_effect=OSError('private'))
    def test_launch_failure(self, run):
        self.assertNotIn('private', str(execute([])))
        self.assertEqual(execute([])['exit_code'], 2)
