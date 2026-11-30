import sqlite3


class UserWriter:
    def __init__(self, connection):
        self.connection = connection

    def create(self, phone):
        """Сохранить телефон и вернуть запись с постоянным ID."""
        try:
            cursor = self.connection.execute('INSERT INTO users(phone) VALUES (?)', (phone,))
            self.connection.commit()
        except sqlite3.IntegrityError as exc:
            raise ValueError('Пользователь с таким телефоном уже существует') from exc
        return dict(self.connection.execute('SELECT * FROM users WHERE id = ?', (cursor.lastrowid,)).fetchone())

    def get_by_phone(self, phone):
        """Найти пользователя для регистрации или входа."""
        row = self.connection.execute('SELECT * FROM users WHERE phone = ?', (phone,)).fetchone()
        return dict(row) if row else None
