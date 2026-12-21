import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from tools.backup import backup

class BackupTests(unittest.TestCase):
    def test_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            project = root / 'game'
            project.mkdir()
            (project / 'project.godot').write_text('[application]')
            (project / 'main.gd').write_text('extends Node')
            (project / '.godot').mkdir()
            (project / '.godot' / 'cache').write_text('generated')
            result = backup(project, root / 'backups')
            with ZipFile(result) as archive:
                self.assertEqual(set(archive.namelist()), {'project.godot', 'main.gd'})
    def test_invalid_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                backup(Path(tmp), Path(tmp) / 'out')
    def test_nested_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'project.godot').touch()
            with self.assertRaises(ValueError):
                backup(root, root / 'backups')

if __name__ == '__main__':
    unittest.main()
