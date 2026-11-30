import sqlite3
import sys
from pathlib import Path
from modules.bookmarks.database import Database
from modules.bookmarks.repository import BookmarkRepository
from modules.bookmarks.service import BookmarksService

APP_DIR = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(APP_DIR.parent))

CATALOG_PATH = (Path(__file__).resolve().parent.parent/ "modules"/ "user-registration")
sys.path.insert(0, str(CATALOG_PATH))
from registration import ConsoleSmsGateway, RegistrationError, RegistrationService

CATALOG_PATH = (
    Path(__file__).resolve().parent.parent
    / "modules"
    / "material-catalog"
)

sys.path.insert(0, str(CATALOG_PATH))
from catalog import CatalogError, get_catalog, get_material

def handle_catalog():
    try:
        query = input('Поиск (Enter — все материалы): ').strip()
        category = input('Категория (Enter — все): ').strip()
        author = input('Автор (Enter — все): ').strip()
        date_from = input('Дата с YYYY-MM-DD (Enter — без ограничения): ').strip()
        date_to = input('Дата по YYYY-MM-DD (Enter — без ограничения): ').strip()
        materials = get_catalog(query=query, category=category, author=author,
                                date_from=date_from, date_to=date_to)
        for item in materials:
            print(f"{item['id']}: {item['title']} — {item['author']} ({item['published_at']})")
        if not materials:
            print('Материалы не найдены')
            return
        material_id = input('ID для просмотра (Enter — назад): ').strip()
        if material_id:
            material = get_material(material_id)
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
            service.remove_bookmark(user_id, material_id)
            print('Закладка удалена')
    else:
        print('Неизвестное действие')


def main():
    database = Database(str(APP_DIR / 'bookmarks-demo.db'))
    try:
        service = BookmarksService(BookmarkRepository(database.connection))
        while True:
            print('\nГлавное меню\n1. Закладки\n2. Регистрация\n3. Каталог\n0. Выход')
            choice = input('Выберите действие: ').strip()
            if choice == '0':
                break
            if choice not in ['1', '2', '3']:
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
            elif choice == '3':
                handle_catalog()

            
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        database.close()


if __name__ == '__main__':
    main()
