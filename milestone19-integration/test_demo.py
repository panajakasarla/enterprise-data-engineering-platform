import unittest
from demo import demo


class DemoTest(unittest.TestCase):
    def test_smoke(self):
        result = demo()
        self.assertEqual(result['published']['status'], 'published')
        self.assertEqual(result['rejected']['status'], 'rejected')
        self.assertTrue(result['previous_output_preserved'])
