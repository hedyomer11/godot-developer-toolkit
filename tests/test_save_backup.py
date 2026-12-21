import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from tools.save_backup import backup_saves

class SaveBackupTests(unittest.TestCase):
    def test_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / 'saves'
            source.mkdir()
            (source / 'slot.json').write_text('{}')
            with ZipFile(backup_saves(source, root / 'backups')) as archive:
                self.assertEqual(archive.read('slot.json'), b'{}')
    def test_nested_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                backup_saves(root, root / 'backups')
