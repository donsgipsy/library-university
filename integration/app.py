import sys
from pathlib import Path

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


def main():
    while True:
        print('\nГлавное меню\n1. Каталог\n0. Выход')
        choice = input('Выберите действие: ').strip()
        if choice == '0':
            break
        if choice == '1':
            handle_catalog()
        else:
            print('Неизвестный пункт меню')


if __name__ == '__main__':
    main()
