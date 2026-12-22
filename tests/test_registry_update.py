import json
import tempfile
import unittest
from pathlib import Path

from scripts.check_registry_update import index, risks


class RegistryUpdate(unittest.TestCase):
    def test_loss_even_if_total_grows(self):
        self.assertEqual(list(risks({'a': {}}, {'b': {}, 'c': {}})), ['a: removed'])

    def test_false_is_a_declaration(self):
        self.assertTrue(list(risks({'a': {'cpu_only_supported': False}}, {'a': {}})))

    def test_suspect_copy(self):
        row = dict(usage_stats={'tests_run': 9}, security_status='reviewed', hardware_requirements='CPU')
        self.assertTrue(list(risks({'a': row}, {'a': row, 'b': row})))
        self.assertFalse(list(risks({'a': row}, {'a': row, 'b': dict(row, security_status='unknown')})))

    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'example.json'
            path.write_text(json.dumps({'capabilities': [{'id': 'a'}] * 2}))
            with self.assertRaises(ValueError):
                index(path)
