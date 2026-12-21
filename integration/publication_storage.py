import json
from pathlib import Path
from datetime import date


CATALOG_FILE = (
    Path(__file__).resolve().parent.parent
    / 'modules'
    / 'material-catalog'
    / 'materials.json'
)


def save_published_material(material, author):
    """Сохраняет опубликованный материал в JSON-каталог."""

    if material.status != 'published':
        raise ValueError('В каталог можно добавлять только опубликованные материалы.')

    with open(CATALOG_FILE, encoding='utf-8') as file:
        materials = json.load(file)

    next_id = max((item['id'] for item in materials), default=0) + 1

    new_material = {
        'id': next_id,
        'title': material.title,
        'author': author.strip(),
        'published_at': material.published_at or date.today().isoformat(),
        'category': material.category,
        'status': 'published',
        'description': material.description,
        'content': material.content
    }

    materials.append(new_material)

    with open(CATALOG_FILE, 'w', encoding='utf-8') as file:
        json.dump(materials, file, ensure_ascii=False, indent=2)

    return new_material