import json
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile


CATALOG_FILE = (
    Path(__file__).resolve().parent.parent
    / 'modules'
    / 'material-catalog'
    / 'materials.json'
)


def catalog_read_path(data_path):
    """Использует учебный каталог до первой записи в отдельный файл данных."""
    return data_path if data_path.exists() else CATALOG_FILE


def save_published_material(material, author, data_path=CATALOG_FILE):
    """Сохраняет опубликованный материал в JSON-каталог."""

    if material.status != 'published':
        raise ValueError('В каталог можно добавлять только опубликованные материалы.')

    with catalog_read_path(data_path).open(encoding='utf-8') as file:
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

    data_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_file = NamedTemporaryFile(
        mode='w', encoding='utf-8', dir=data_path.parent, delete=False,
    )
    temporary_path = Path(temporary_file.name)
    try:
        with temporary_file:
            json.dump(materials, temporary_file, ensure_ascii=False, indent=2)
        temporary_path.replace(data_path)
    finally:
        temporary_path.unlink(missing_ok=True)

    return new_material
