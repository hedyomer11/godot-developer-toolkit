import tempfile
import unittest
from pathlib import Path
from tools.project_check import inspect_project

class InventoryTests(unittest.TestCase):
    def test_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'project.godot').write_bytes(b'abc')
            (root / 'main.gd').write_bytes(b'1234')
            (root / '.godot').mkdir()
            (root / '.godot' / 'cache').write_bytes(b'ignored')
            result = inspect_project(root)
            self.assertEqual(result['files'], 2)
            self.assertEqual(result['bytes'], 7)
            self.assertEqual(result['by_extension'], {'.godot': 1, '.gd': 1})
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                inspect_project(Path(tmp))
