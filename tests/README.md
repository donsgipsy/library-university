# Тестирование библиотеки

## ПЗ № 7. Ручное тестирование

| Участник | Модуль другого разработчика | Тест-кейсы | Тестовые данные | Результаты |
| --- | --- | --- | --- | --- |
| Гринь Вероника | Каталог материалов Филимоновой Евгении | [Каталог](manual/test-cases/grin.md), [публикация и поиск](manual/test-cases/grin-e2e.md) | [Наборы CAT-BASE и CAT-FILE](manual/test-data/grin-catalog.md) | [Журнал прогонов и дефекты](manual/test-results/grin-run-01.md) |

Для воспроизведения исходного прогона используйте отдельную копию [коммита ПЗ № 6](https://github.com/donsgipsy/library-university/commit/cf804252525f1a54dab78baec8037dd575377988). Запуск общего меню описан в [integration/README.md](../integration/README.md). В тестовой копии допускается создание отдельной базы `integration/bookmarks-demo.db`. Инструкции для каждого сценария указаны в тест-кейсах.

## Автоматические проверки закладок

[Модульные тесты закладок](unit/bookmarks/test_bookmarks.py) используют стандартную библиотеку `unittest` и SQLite в памяти. Команда из корня репозитория:

```bash
python3 -B -m unittest discover -s tests/unit/bookmarks -v
```

[Снимок прогона из ПЗ № 5](unit/bookmarks/image.png).
