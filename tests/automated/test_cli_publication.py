import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def run_cli(project, data_dir, inputs):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-B", "integration/app.py"],
        cwd=project,
        env={
            **os.environ,
            "BOOKMARKS_DB_PATH": str(data_dir / "bookmarks.db"),
            "CATALOG_DATA_PATH": str(data_dir / "catalog.json"),
        },
        input="\n".join(inputs) + "\n",
        capture_output=True,
        encoding="utf-8",
        timeout=10,
    )
    assert result.returncode == 0, result.stderr or result.stdout
    return result.stdout


@pytest.mark.smoke
@pytest.mark.integration
def test_published_material_remains_in_catalog_after_restart(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    for directory in ("integration", "modules"):
        shutil.copytree(
            PROJECT_ROOT / directory,
            tmp_path / directory,
            ignore=shutil.ignore_patterns("__pycache__", "*.db", "*.db-*"),
        )
    seed_path = tmp_path / "modules" / "material-catalog" / "materials.json"
    seed = [{
        "id": 1, "title": "Исходный материал", "author": "Автор",
        "category": "Лекции", "description": "", "content": "Учебный текст",
        "published_at": "2026-01-01", "status": "published",
    }]
    seed_path.write_text(json.dumps(seed, ensure_ascii=False), encoding="utf-8")

    title = "Материал сквозного smoke-теста"
    author = "Автор проверки"
    content = "Текст материала"
    catalog_query = ["3", title, "", "", "", "", "2"]
    publication = run_cli(
        tmp_path,
        data_dir,
        ["4", title, content, "Описание", "Лекции", author, "", "y", *catalog_query, "0"],
    )
    assert "Материал опубликован и добавлен в каталог" in publication
    assert f"\n{title}\n{content}\n" in publication

    # Второй процесс найдёт только материал, сохранённый на диске.
    catalog = run_cli(tmp_path, data_dir, [*catalog_query, "0"])
    assert f"2: {title} — {author} (" in catalog
    assert f"\n{title}\n{content}\n" in catalog
    assert json.loads(seed_path.read_text(encoding="utf-8")) == seed
    stored = json.loads((data_dir / "catalog.json").read_text(encoding="utf-8"))
    assert stored[0] == seed[0]
    assert stored[1]["title"] == title
