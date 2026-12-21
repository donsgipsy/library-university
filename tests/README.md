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

## ПЗ № 8. Командный интеграционный тест (задание 6)

[`test_material_shared_after_publication`](automated/test_integration_interfaces.py) автоматизирует чтение опубликованного материала по ID, часть шага 4 сценария [TC-GRIN-E2E-01](manual/test-cases/grin-e2e.md). `MaterialWriter` создаёт черновик в SQLite в памяти. Тест проверяет, что `MaterialReader` не выдаёт черновик и после публикации читает название и список вложений из той же базы. Поиск по названию через общее меню проверяется в [сквозном прогоне ПЗ № 7](manual/test-results/grin-e2e-run-01.md).

Запуск из корня репозитория:

```bash
python3 -B -m unittest discover -s tests/automated -p test_integration_interfaces.py -v
```

Локальный прогон до переноса файла, 14.12.2026 в Ubuntu, Python 3.12.3, коммит `eea3c8b`: оба теста интерфейсов прошли.

Полный набор автоматизированных тестов:

```bash
python3 -B -m unittest discover -s tests/automated
```

## ПЗ № 8. Локальные прогоны и проверка ветки

Для запуска из корня репозитория в Ubuntu создайте виртуальное окружение и установите зависимости. [Зависимости тестов](../requirements-dev.txt).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Прогон 14.12.2026 выполнен в Ubuntu (WSL 2), Python 3.12.3, pytest 9.2.0. Проверена рабочая копия ветки `veronika` с локальными изменениями на базе коммита `eea3c8b`.

| Набор | Команда из корня репозитория | Прошло | Исключено фильтром |
| --- | --- | ---: | ---: |
| Полный | `python -B -m pytest -q` | 63 | 0 |
| Smoke | `python -B -m pytest -m smoke -q` | 4 | 59 |
| Без smoke | `python -B -m pytest -m "not smoke" -q` | 59 | 4 |
| Интеграционный | `python -B -m pytest -m integration -q` | 2 | 61 |

В полный прогон и прогон без smoke вошли 23 успешно выполненных подпроверки `unittest.subTest`. В smoke входят добавление закладки, просмотр списка опубликованных материалов, публикация с вложением и успешная регистрация.

Workflow `Feature tests` настроен на пуш в `veronika` и `feature/**`. Установка зависимостей и запуск без smoke повторены в отдельном чистом окружении Ubuntu, все 59 выбранных тестов прошли. Удалённый прогон GitHub Actions Workflow `Feature tests` успешно выполнен на ветке `veronika`, коммит `19796a1`. Результат: Success. [Ссылка на успешный прогон](https://github.com/donsgipsy/library-university/actions/runs/49303107094).

## Автоматические проверки закладок

[Ранее написанные тесты закладок](automated/test_bookmarks.py) проверяют операции модуля закладок. Для запуска используются стандартная библиотека `unittest` и SQLite в памяти. Команда из корня репозитория:

```bash
python3 -B -m unittest discover -s tests/automated -p test_bookmarks.py -v
```

## Автоматические проверки регистрации

[Тесты регистрации](automated/test_registration.py) запускаются из корня репозитория.

```bash
python3 -B -m unittest discover -s tests/automated -p test_registration.py -v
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

## ПЗ № 9. Запуск автоматических тестов в Docker

Для изолированного запуска актуальных автоматических тестов проекта создан отдельный файл `Dockerfile.test`.

Тестовый Docker-образ собирается на основе Python 3.12 slim. Для установки тестовых зависимостей используется файл `requirements-dev.txt`. В образ включаются исходный код проекта и автоматические тесты.

### Сборка тестового образа

Команда выполняется из корня репозитория:

```powershell
docker build -f Dockerfile.test -t library-university:test .
```

### Запуск автоматических тестов

```powershell
docker run --rm library-university:test
```

### Результаты успешного запуска

Выполнен полный набор автоматических тестов ПЗ № 8.

Результат:
- 63 теста пройдены успешно;
- 23 под-теста пройдены успешно;
- код завершения процесса — `0`.

### Проверка неуспешного запуска

Для проверки обработки ошибки и ненулевого кода завершения выполнена команда:

```powershell
docker run --rm library-university:test python -c "import sys; sys.exit(1)"
```

Ожидаемый результат:
- процесс завершается с кодом `1`;
- Docker возвращает ненулевой код завершения.

### Итог

Тестовый Docker-образ успешно собирается. Автоматические тесты запускаются внутри контейнера. Проверены оба сценария завершения процесса: успешный (код `0`) и неуспешный (код `1`).
