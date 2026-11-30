"""Локальное меню для проверки модуля закладок."""

import sqlite3
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(APP_DIR.parent))

from modules.bookmarks.database import Database
from modules.bookmarks.repository import BookmarkRepository
from modules.bookmarks.service import BookmarksService


def handle_bookmarks(service):
    """Выполнить одну операцию с закладками указанного пользователя."""
    user_id = int(input('ID пользователя: '))
    action = input('1 — добавить, 2 — показать, 3 — удалить: ').strip()
    if action == '2':
        bookmarks = service.get_user_bookmarks(user_id)
        for bookmark in bookmarks:
            print(f'Материал ID: {bookmark.material_id}')
        if not bookmarks:
            print('Закладок нет')
    elif action in ('1', '3'):
        material_id = int(input('ID материала: '))
        if action == '1':
            service.add_bookmark(user_id, material_id)
            print('Закладка добавлена')
        else:
            service.remove_bookmark(user_id, material_id)
            print('Закладка удалена')
    else:
        print('Неизвестное действие')


def main():
    database = Database(str(APP_DIR / 'bookmarks-demo.db'))
    try:
        service = BookmarksService(BookmarkRepository(database.connection))
        while True:
            print('\nГлавное меню\n1. Закладки\n0. Выход')
            choice = input('Выберите действие: ').strip()
            if choice == '0':
                break
            if choice != '1':
                print('Неизвестный пункт меню')
                continue

            try:
                handle_bookmarks(service)
            except (ValueError, sqlite3.Error) as exc:
                print(f'Ошибка закладок: {exc}')
            except OverflowError:
                print('Ошибка закладок: слишком большой ID')
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        database.close()


if __name__ == '__main__':
    main()
