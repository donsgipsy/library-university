"""Общее меню библиотеки."""

import os
import sqlite3
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
PROJECT_DIR = APP_DIR.parent
MODULES_DIR = PROJECT_DIR / 'modules'

if not __package__:
    sys.path.insert(0, str(PROJECT_DIR))

for directory in ('user-registration', 'material-catalog', 'material-publication'):
    sys.path.insert(0, str(MODULES_DIR / directory))

from catalog import CatalogError, get_catalog, get_material
from modules.bookmarks.database import Database
from modules.bookmarks.repository import BookmarkRepository
from modules.bookmarks.service import BookmarksService
from registration import ConsoleSmsGateway, RegistrationError, RegistrationService
from services import MaterialPublicationService
from publication_storage import CATALOG_FILE, catalog_read_path, save_published_material
from validators import ValidationError


def handle_catalog(data_path=CATALOG_FILE):
    try:
        query = input('Поиск (Enter — все материалы): ').strip()
        category = input('Категория (Enter — все): ').strip()
        author = input('Автор (Enter — все): ').strip()
        date_from = input('Дата с YYYY-MM-DD (Enter — без ограничения): ').strip()
        date_to = input('Дата по YYYY-MM-DD (Enter — без ограничения): ').strip()
        source = catalog_read_path(data_path)
        materials = get_catalog(query=query, category=category, author=author,
                                date_from=date_from, date_to=date_to, path=source)
        for item in materials:
            print(f"{item['id']}: {item['title']} — {item['author']} ({item['published_at']})")
        if not materials:
            print('Материалы не найдены. Измените ключевые слова или фильтры и повторите поиск.')
            return
        material_id = input('ID для просмотра (Enter — назад): ').strip()
        if material_id:
            material = get_material(material_id, path=source)
            print(f"\n{material['title']}\n{material['content']}")
    except CatalogError as exc:
        print(f'Ошибка каталога: {exc}')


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


def handle_publication(service, data_path=CATALOG_FILE):
    try:
        title = input('Название: ')
        content = input('Содержание: ')
        description = input('Описание: ')
        category = input('Категория: ')
        author = input('Автор: ').strip()

        files = [
            path.strip()
            for path in input('Пути к файлам через запятую: ').split(',')
            if path.strip()
        ]

        if not author:
            raise ValueError('Необходимо указать автора.')

        material = service.save_draft(
            title, content, description, category, files
        )
        print(f'Черновик создан, ID: {material.id}')

        if input('Опубликовать? (y/n): ').strip().lower() == 'y':
            published = service.publish_material(material.id)
            save_published_material(published, author, data_path)
            print('Материал опубликован и добавлен в каталог')

    except (ValidationError, OSError, ValueError) as exc:
        print(f'Ошибка публикации: {exc}')


def handle_bookmarks(service):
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
            confirmation = input('Удалить материал из закладок? (да/нет): ').strip().lower()
            if confirmation not in ('да', 'y'):
                print('Удаление отменено')
                return
            service.remove_bookmark(user_id, material_id)
            print('Закладка удалена')
    else:
        print('Неизвестное действие')


def main():
    db_path = os.environ.get('BOOKMARKS_DB_PATH') or str(APP_DIR / 'bookmarks-demo.db')
    catalog_path = Path(os.environ.get('CATALOG_DATA_PATH') or CATALOG_FILE)
    database = Database(db_path)
    try:
        bookmarks_service = BookmarksService(BookmarkRepository(database.connection))
        registration_service = RegistrationService(ConsoleSmsGateway())
        publication_service = MaterialPublicationService()

        while True:
            print(
                '\nГлавное меню\n'
                '1. Закладки\n'
                '2. Регистрация\n'
                '3. Каталог\n'
                '4. Публикация материала\n'
                '0. Выход'
            )
            choice = input('Выберите действие: ').strip()
            if choice == '0':
                break
            if choice == '1':
                try:
                    handle_bookmarks(bookmarks_service)
                except (ValueError, sqlite3.Error) as exc:
                    print(f'Ошибка закладок: {exc}')
                except OverflowError:
                    print('Ошибка закладок: слишком большой ID')
            elif choice == '2':
                handle_registration(registration_service)
            elif choice == '3':
                handle_catalog(catalog_path)
            elif choice == '4':
                handle_publication(publication_service, catalog_path)
            else:
                print('Неизвестный пункт меню')
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        database.close()


if __name__ == '__main__':
    main()
