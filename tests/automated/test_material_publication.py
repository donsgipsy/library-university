import os
import sys
import tempfile
import unittest
from pathlib import Path
import pytest

MODULE_DIR = Path(__file__).resolve().parents[2] / 'modules' / 'material-publication'
sys.path.insert(0, str(MODULE_DIR))
from services import MaterialPublicationService
from validators import ValidationError
MAX_SIZE = 50 * 1024 * 1024

class MaterialPublicationTests(unittest.TestCase):
    def setUp(self):
        self.service = MaterialPublicationService()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
    def make_file(self, name, size=10):
        path = os.path.join(self.tmp.name, name)
        with open(path, 'wb') as f:
            f.truncate(size)
        return path
    def save(self, title='Лекция 1', files=None):
        return self.service.save_draft(
            title, 'Введение в программную инженерию', 'Тест', 'Лекции', files
        )
    def assert_rejected(self, **kwargs):
        with self.assertRaises(ValidationError):
            self.save(**kwargs)
        self.assertEqual(self.service.get_all_materials(), [])
    @pytest.mark.smoke
    def test_01_publish_with_file(self):
        path = self.make_file('test.pdf')
        material = self.service.publish_material(self.save(files=[path]).id)
        self.assertEqual(material.status, 'published')
        self.assertIsNotNone(material.published_at)
        self.assertEqual(material.files, [path])
    @pytest.mark.smoke
    def test_02_empty_title(self):
        self.assert_rejected(title='')
    def test_03_wrong_format(self):
        self.assert_rejected(files=[self.make_file('virus.exe')])
    def test_04_missing_file(self):
        self.assert_rejected(files=[os.path.join(self.tmp.name, 'missing.pdf')])
    def test_05_size_below_limit(self):
        material = self.save(files=[self.make_file('a.pdf', MAX_SIZE - 1)])
        self.assertEqual(material.status, 'draft')
    def test_06_size_equal_limit(self):
        material = self.save(files=[self.make_file('b.pdf', MAX_SIZE)])
        self.assertEqual(material.status, 'draft')
    def test_07_size_above_limit(self):
        self.assert_rejected(files=[self.make_file('c.pdf', MAX_SIZE + 1)])
    def test_08_draft_without_publication(self):
        material = self.save()
        self.assertEqual(material.status, 'draft')
        self.assertFalse(material.published_at)
if __name__ == '__main__':
    unittest.main(verbosity=2)
