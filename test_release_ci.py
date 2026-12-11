import subprocess
import unittest
from unittest.mock import Mock
from release_ci import run


class CITests(unittest.TestCase):
    def test_success(self):
        runner = Mock(return_value=Mock(returncode=0))
        self.assertEqual(run('.', runner), 0)
        self.assertEqual(runner.call_count, 2)

    def test_failure(self):
        runner = Mock(return_value=Mock(returncode=1))
        self.assertEqual(run('.', runner), 1)
        self.assertEqual(runner.call_count, 1)

    def test_timeout(self):
        self.assertEqual(run('.', Mock(side_effect=subprocess.TimeoutExpired('test', 600))), 2)

    def test_launch_error(self):
        self.assertEqual(run('.', Mock(side_effect=OSError())), 2)
