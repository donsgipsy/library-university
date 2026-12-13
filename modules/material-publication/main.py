from services import MaterialPublicationService
from validators import ValidationError
def print_material(material):
    print(f'id материала: {material.id}')
    print(f'название: {material.title}')
    print(f"содержание материала: {material.content[:60]}{'...' if len(material.content) > 60 else ''}")
    print(f"описание материала: {material.description or '-'}")
    print(f'категория материала: {material.category}')
    print(f"файлы материала: {', '.join(material.files) if material.files else '-'}")
    print(f'статус: {material.status}')
    print(f'материал создан: {material.created_at}')
    print(f"материал опубликован: {material.published_at or '-'}")
def ask(prompt, current='', allow_clear=False):
    suffix = f' [{current}]' if current else ''
    value = input(f'{prompt}{suffix}: ')
    if allow_clear and value.strip() == '-':
        return ''
    return value if value.strip() else current
def run():
    print('модуль публикации материалов')
    service = MaterialPublicationService()
    print('создание черновика')
    title = content = description = category = files_input = ''
    while True:
        title = ask('введите название материала', title)
        content = ask('введите содержание материала', content)
        description = ask('введите описание материала (enter для пропуска, - чтобы очистить)', description, True)
        category = ask('введите категорию материала', category)
        files_input = ask('введите пути к файлам через запятую (enter для пропуска, - чтобы убрать файлы)', files_input, True)
        files = [f.strip() for f in files_input.split(',') if f.strip()]
        try:
            material = service.save_draft(title, content, description, category, files)
            break
        except ValidationError as e:
            print(e)
            if input('исправить ввод? (y/n): ').strip().lower() != 'y':
                print('ввод отменён')
                return
    print(f'\nчерновик сохранен, id: {material.id}')
    print_material(material)
    print('публикация материала')
    choice = input('опубликовать материал? (y/n): ').strip().lower()
    if choice == 'y':
        try:
            published = service.publish_material(material.id)
            print('материал опубликован')
            print_material(published)
        except ValidationError as e:
            print(f'\n{e}')
    else:
        print('материал остался в черновиках')
if __name__ == '__main__':
    run()