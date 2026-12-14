# Тестирование библиотеки
## ПЗ № 7. Ручное тестирование

| Участник | Модуль другого разработчика | Тест-кейсы | Тестовые данные | Результаты |
| --- | --- | --- | --- | --- |
| Гринь Вероника | Каталог материалов Филимоновой Евгении | [16 сценариев каталога](manual/test-cases/grin.md) | [Наборы CAT-BASE и CAT-FILE](manual/test-data/grin-catalog.md) | [Журнал прогонов и дефекты](manual/test-results/grin-run-01.md) |
| Лушникова Анна | Публикация материалов Хоптяной Марии | [Сценарии и покрытие](manual/test-cases/lushnikova.md) | [Предусловия и данные](manual/test-cases/lushnikova.md#предусловия-и-тестовые-данные) | [Прогон 01](manual/test-results/lushnikova-run-01.md), [повторный прогон 02](manual/test-results/lushnikova-run-02.md) |

По модулю публикации доступны [отчёт Лушниковой Анны](../docs/md/lushnikova-report.md), [BUG-PUB-01](manual/bug-reports/BUG-PUB-01.md) и [BUG-PUB-02](manual/bug-reports/BUG-PUB-02.md).

Для воспроизведения прогона каталога используйте отдельную копию [коммита ПЗ № 6](https://github.com/donsgipsy/library-university/commit/cf804252525f1a54dab78baec8037dd575377988). Запуск общего меню описан в [integration/README.md](../integration/README.md). В тестовой копии допускается создание отдельной базы `integration/bookmarks-demo.db`. Инструкции для каждого сценария указаны в тест-кейсах.

## Сквозной сценарий

Сценарий «публикация → каталог» затрагивает два модуля и относится к командной части ПЗ № 7. [Описание](manual/test-cases/grin-e2e.md) и [результат технического прогона](manual/test-results/grin-e2e-run-01.md).

## Автоматические проверки закладок

[Ранее написанные тесты закладок](test_bookmarks.py) проверяют операции модуля закладок. Для запуска используются стандартная библиотека `unittest` и SQLite в памяти. Команда из корня репозитория:

```bash
python3 -B -m unittest discover -s tests -p test_bookmarks.py -v
```

## Автоматические проверки регистрации

[Тесты регистрации](test_registration.py) запускаются из корня репозитория.

```bash
python3 -B -m unittest discover -s tests -p test_registration.py -v
```


- [Тест-кейсы](manual/test-cases/user-registration.md)
- [Результаты прогона](manual/test-results/user-registration-run-01.md)
- [Проверка исправления BUG-01](manual/test-results/user-registration-run-02.md)
- [BUG-01](manual/bug-reports/BUG-01.md)


**Проверяемый модуль:** модуль закладок (`bookmarks`), разработчик — Гринь Вероника, `modules/bookmarks`
**Требования:** ФТ-4, UC-4.1 (добавление), UC-4.2 (просмотр), UC-4.3 (удаление)

| Файл | Назначение |
| --- | --- |
| [manual/test-cases/filimonova.md](manual/test-cases/filimonova.md) | 25 тест-кейсов `TC-FILIM-01…25`, покрытие требований, подготовка среды, вопросы разработчику |
| [manual/test-results/filimonova-run-01.md](manual/test-results/filimonova-run-01.md) | журнал прогона 01: ожидаемое и фактическое поведение, статусы, сводка |
| [manual/bug-reports/](manual/bug-reports/) | баг-репорты `BUG-FILIMONOVA-01 … 05` |

