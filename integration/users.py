
class UserReader:
    def __init__(self, connection):
        self.connection = connection

    def get_by_id(self, user_id):
        """Вернуть пользователя по постоянному ID или None."""
        if not isinstance(user_id, int) or isinstance(user_id, bool) or user_id <= 0:
            raise ValueError('ID пользователя должен быть положительным целым числом')
        row = self.connection.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
        return dict(row) if row else None

    def exists(self, user_id):
        """Проверить существование пользователя перед работой с закладками."""
        return self.get_by_id(user_id) is not None
