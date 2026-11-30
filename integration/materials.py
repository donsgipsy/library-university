import json


def _as_dict(row):
    material = dict(row)
    material['files'] = json.loads(material['files'])
    return material


class MaterialReader:
    def __init__(self, connection):
        self.connection = connection

    def list_published(self):
        """Вернуть опубликованные материалы для поиска и фильтрации."""
        rows = self.connection.execute(
            "SELECT * FROM materials WHERE status = 'published' ORDER BY published_at DESC, id DESC")
        return [_as_dict(row) for row in rows]

    def get_published(self, material_id):
        """Вернуть опубликованный материал по ID или None."""
        row = self.connection.execute(
            "SELECT * FROM materials WHERE id = ? AND status = 'published'", (material_id,)).fetchone()
        return _as_dict(row) if row else None

    def get_summary(self, material_id):
        """Вернуть краткие сведения для закладок или None."""
        material = self.get_published(material_id)
        if material is None:
            return None
        return {key: material[key] for key in ('id', 'title', 'author', 'description')}
