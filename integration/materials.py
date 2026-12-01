"""Интерфейс записи материалов для Марии. Принимает соединение database.connect()."""
import json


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
