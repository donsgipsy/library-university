import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from database import connect
from materials import MaterialReader, MaterialWriter
from users import UserWriter, UserReader


class InterfacesTest(unittest.TestCase):
    def setUp(self):
        self.db = connect(':memory:')
        self.addCleanup(self.db.close)

    def test_user_shared_between_interfaces(self):
        user = UserWriter(self.db).create('+79991234567')
        self.assertEqual(UserWriter(self.db).get_by_phone(user['phone']), user)
        self.assertTrue(UserReader(self.db).exists(user['id']))
        self.assertFalse(UserReader(self.db).exists(user['id'] + 1))

    def test_material_shared_after_publication(self):
        writer, reader = MaterialWriter(self.db), MaterialReader(self.db)
        material_id = writer.create({'title': 'SQL', 'author': 'Автор', 'content': 'Текст',
            'description': '', 'category': 'Базы данных', 'files': ['test.pdf'],
            'status': 'draft', 'created_at': '2026-01-01', 'published_at': None})
        self.assertIsNone(reader.get_published(material_id))
        writer.publish(material_id, '2026-01-02')
        self.assertEqual(reader.get_published(material_id)['files'], ['test.pdf'])
        self.assertEqual(reader.get_summary(material_id)['title'], 'SQL')
        with self.assertRaises(ValueError):
            writer.publish(material_id, '2026-01-02')


if __name__ == '__main__':
    unittest.main()
