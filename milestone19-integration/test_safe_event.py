import unittest
import uuid
from safe_event import sanitize


class SafeEventTests(unittest.TestCase):
    def setUp(self):
        self.event = dict(run_id=str(uuid.uuid4()), exit_code=1, duration_ms=10,
                          report={'duplicate': 'private@example.com'}, path='/private/file')

    def test_allowlist(self):
        result = sanitize(self.event)
        self.assertEqual(set(result), {'run_id', 'event', 'exit_code', 'status', 'duration_ms'})
        self.assertNotIn('private', str(result))

    def test_status_is_derived(self):
        self.event['status'] = 'private'
        self.assertEqual(sanitize(self.event)['status'], 'rejected')

    def test_invalid_fields(self):
        for key, value in [('run_id', 'secret'), ('exit_code', True), ('duration_ms', -1), ('exit_code', 9)]:
            with self.subTest(key=key, value=value):
                with self.assertRaises(ValueError):
                    sanitize(dict(self.event, **{key: value}))

    def test_missing_field(self):
        del self.event['run_id']
        with self.assertRaises(KeyError):
            sanitize(self.event)
