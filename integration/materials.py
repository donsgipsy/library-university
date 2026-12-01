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

class MaterialWriter:
    def __init__(self, connection):
        self.connection = connection

    def create(self, material):
        """Сохранить словарь черновика и вернуть назначенный ID."""
        if material['status'] != 'draft':
            raise ValueError('Создавать можно только черновик')
        cursor = self.connection.execute(
            """INSERT INTO materials
            (title, author, content, description, category, files, status, created_at, published_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (material['title'], material['author'], material['content'],
             material['description'], material['category'],
             json.dumps(material.get('files', []), ensure_ascii=False),
             material['status'], material['created_at'], material.get('published_at')),
        )
        self.connection.commit()
        return cursor.lastrowid

    def publish(self, material_id, published_at):
        """Опубликовать существующий черновик с датой YYYY-MM-DD."""
        from datetime import date
        try:
            if date.fromisoformat(published_at).isoformat() != published_at:
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError('Дата должна иметь формат YYYY-MM-DD') from None
        cursor = self.connection.execute(
            "UPDATE materials SET status = 'published', published_at = ? "
            "WHERE id = ? AND status = 'draft'", (published_at, material_id))
        if not cursor.rowcount:
            raise ValueError('Черновик не найден или уже опубликован')
        self.connection.commit()
