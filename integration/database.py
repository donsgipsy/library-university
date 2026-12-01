"""Общая схема SQLite для интерфейсов участников."""
import sqlite3
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parent / "library.db"


def connect(db_path=DEFAULT_DB):
    connection = sqlite3.connect(str(db_path))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone TEXT NOT NULL UNIQUE,
            role TEXT NOT NULL DEFAULT 'Читатель'
        );
        CREATE TABLE IF NOT EXISTS materials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            content TEXT NOT NULL,
            description TEXT NOT NULL DEFAULT '',
            category TEXT NOT NULL,
            files TEXT NOT NULL DEFAULT '[]',
            status TEXT NOT NULL CHECK(status IN ('draft', 'published')),
            created_at TEXT NOT NULL,
            published_at TEXT,
            CHECK(status = 'draft' OR published_at IS NOT NULL)
        );
        CREATE TABLE IF NOT EXISTS bookmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            material_id INTEGER NOT NULL REFERENCES materials(id),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, material_id)
        );
    """)
    return connection
