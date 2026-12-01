"""Вариант общего меню Марии: создание и публикация материала."""
import sys
from pathlib import Path

MATERIAL_PATH = (Path(__file__).resolve().parent.parent /'modules' /'material-publication')

sys.path.insert(0, str(MATERIAL_PATH))
from services import MaterialPublicationService
from validators import ValidationError


def handle_publication(service):
    try:
        title = input('Название: ')
        content = input('Содержание: ')
        description = input('Описание: ')
        category = input('Категория: ')
        files = [path.strip() for path in input('Пути к файлам через запятую: ').split(',') if path.strip()]
        material = service.save_draft(title, content, description, category, files)
        print(f'Черновик создан, ID: {material.id}')
        if input('Опубликовать? (y/n): ').strip().lower() == 'y':
            service.publish_material(material.id)
            print('Материал опубликован')
    except (ValidationError, OSError) as exc:
        print(f'Ошибка публикации: {exc}')


def main():
    service = MaterialPublicationService()
    while True:
        print('\nГлавное меню\n1. Публикация материала\n0. Выход')
        choice = input('Выберите действие: ').strip()
        if choice == '0':
            break
        if choice == '1':
            handle_publication(service)
        else:
            print('Неизвестный пункт меню')


if __name__ == '__main__':
    main()
