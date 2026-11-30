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

CATALOG_PATH = (Path(__file__).resolve().parent.parent/ "modules"/ "user-registration")
sys.path.insert(0, str(CATALOG_PATH))
from registration import ConsoleSmsGateway, RegistrationError, RegistrationService


def handle_registration(service):
    phone = input('Номер телефона (+79991234567): ').strip()
    try:
        service.request_code(phone)
        code = input('Код из SMS: ').strip()
        session = service.confirm(phone, code)
        print(f'Пользователь зарегистрирован, ID: {session.user.id}')
        return session
    except RegistrationError as exc:
        print(f'Ошибка регистрации: {exc}')
        return None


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
            print('\nГлавное меню\n1. Закладки\n2. Регистрация\n0. Выход')
            choice = input('Выберите действие: ').strip()
            if choice == '0':
                break
            if choice not in ['1', '2']:
                print('Неизвестный пункт меню')
                continue
            elif choice == "1":
                try:
                    handle_bookmarks(service)
                except (ValueError, sqlite3.Error) as exc:
                    print(f'Ошибка закладок: {exc}')
                except OverflowError:
                    print('Ошибка закладок: слишком большой ID')
            elif choice == '2':
                new_session = handle_registration(service)
                if new_session is not None:
                    session = new_session

            
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        database.close()



if __name__ == '__main__':
    main()
