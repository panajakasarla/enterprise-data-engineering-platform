import subprocess
import unittest
from unittest.mock import Mock
from release_check import check, GATES


class ReleaseTests(unittest.TestCase):
    def test_success(self):
        runner = Mock(return_value=subprocess.CompletedProcess([], 0))
        self.assertEqual(check('.', runner), 0)
        self.assertEqual(runner.call_count, len(GATES))

    def test_fail_fast(self):
        runner = Mock(return_value=subprocess.CompletedProcess([], 1))
        self.assertEqual(check('.', runner), 1)
        self.assertEqual(runner.call_count, 1)

    def test_timeout(self):
        runner = Mock(side_effect=subprocess.TimeoutExpired([], 180))
        self.assertEqual(check('.', runner), 2)

    def test_launch_error(self):
        self.assertEqual(check('.', Mock(side_effect=OSError())), 2)
