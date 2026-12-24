# Тестирование библиотеки

Автотесты находятся в [`automated/`](automated/), сценарии и журналы ручных проверок — в [`manual/`](manual/).

## Запуск автотестов

Из корня репозитория создайте виртуальное окружение на Python 3.12 и установите [зависимости тестов](../requirements-dev.txt). Команды для Linux и WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

В PowerShell создайте окружение командой `python -m venv .venv` и установите зависимости командой `./.venv/Scripts/python.exe -m pip install -r requirements-dev.txt`. В командах запуска проверок используйте тот же интерпретатор вместо `python`.

| Набор | Команда из корня репозитория | Локальный результат |
| --- | --- | ---: |
| Полный | `python -B -m pytest --strict-markers -q` | 64 |
| Smoke | `python -B -m pytest --strict-markers -m smoke -q` | 9 |
| Без smoke | `python -B -m pytest --strict-markers -m "not smoke" -q` | 55 |
| Интеграционный | `python -B -m pytest --strict-markers -m integration -q` | 3 |

В полном прогоне прошли также 23 подпроверки `unittest.subTest`. Интеграционный набор пересекается со smoke: сквозной тест меню имеет обе метки. `--strict-markers` сообщает об ошибке, если в тестах использована незарегистрированная метка.

### Smoke-набор

Список проверок выводит команда `python -B -m pytest -m smoke --collect-only -q`. Метка `@pytest.mark.smoke` стоит над каждым тестом из таблицы.

| Тест | Что проверяет |
| --- | --- |
| [`test_add_bookmark`](automated/test_bookmarks.py) | Создание закладки. |
| [`test_remove_bookmark`](automated/test_bookmarks.py) | Удаление закладки пользователя. |
| [`test_only_published_materials_are_listed`](automated/test_catalog.py) | Показ только опубликованных материалов. |
| [`test_single_keyword`](automated/test_catalog.py) | Поиск материала по ключевому слову. |
| [`test_success_and_single_use`](automated/test_registration.py) | Подтверждение регистрации и однократное использование кода. |
| [`test_five_failures_lock_even_after_resend`](automated/test_registration.py) | Блокировка после пяти неверных попыток сохраняется после повторной отправки кода. |
| [`test_01_publish_with_file`](automated/test_material_publication.py) | Публикация материала с допустимым вложением. |
| [`test_02_empty_title`](automated/test_material_publication.py) | Отклонение материала с пустым заголовком. |
| [`test_published_material_remains_in_catalog_after_restart`](automated/test_cli_publication.py) | Публикация, поиск и открытие карточки после перезапуска приложения. |

В GitHub Actions [Smoke main](../.github/workflows/smoke.yml) запускает быстрый набор после обновления `main`. [Feature tests](../.github/workflows/features.yml) запускает набор без smoke на ветках `feature/**` и `veronika`. [PR quality](../.github/workflows/pr.yml) запускает полный набор для PR в `main`. [Docker delivery](../.github/workflows/docker-delivery.yml) прогоняет автотесты в тестовом образе и отдельно проверяет меню рабочего образа.

## ПЗ № 7. Ручное тестирование

| Участник | Проверенный модуль | Тест-кейсы и данные | Результаты |
| --- | --- | --- | --- |
| Гринь Вероника | Каталог Филимоновой Евгении | [16 сценариев](manual/test-cases/grin.md), [данные CAT-BASE и CAT-FILE](manual/test-data/grin-catalog.md) | [Журнал и дефекты](manual/test-results/grin-run-01.md) |
| Филимонова Евгения | Закладки Гринь Вероники | [25 сценариев, данные и предусловия](manual/test-cases/filimonova.md) | [Журнал и исправления](manual/test-results/filimonova-run-01.md) |
| Лушникова Анна | Публикация Хоптяной Марии | [Сценарии и данные](manual/test-cases/lushnikova.md) | [Прогон 01](manual/test-results/lushnikova-run-01.md), [прогон 02](manual/test-results/lushnikova-run-02.md) |
| Хоптяная Мария | Регистрация Лушниковой Анны | [10 сценариев и данные](manual/test-cases/user-registration.md) | [Прогон 01](manual/test-results/user-registration-run-01.md), [проверка исправления BUG-01](manual/test-results/user-registration-run-02.md) |

Для воспроизведения исходного прогона каталога используйте временную копию [коммита ПЗ № 6](https://github.com/donsgipsy/library-university/commit/cf804252525f1a54dab78baec8037dd575377988). Порядок запуска меню описан в [инструкции по интеграционной сборке](../integration/README.md). Карточки дефектов находятся в [`manual/bug-reports/`](manual/bug-reports/).

### Сквозной сценарий

Сценарий [TC-GRIN-E2E-01](manual/test-cases/grin-e2e.md) проверяет публикацию материала и его открытие через каталог. В [журнале](manual/test-results/grin-e2e-run-01.md) сохранены исходные результаты ПЗ № 7 и повторная проверка исправления на опубликованных образах ПЗ № 9.

## ПЗ № 8. Командный интеграционный тест (задание 6)

[`test_material_shared_after_publication`](automated/test_integration_interfaces.py) проверяет часть шага 4 [TC-GRIN-E2E-01](manual/test-cases/grin-e2e.md) через интерфейсы SQLite. До публикации `MaterialReader` не выдаёт черновик. После публикации тот же интерфейс читает по ID название и вложения. Второй метод в этом файле проверяет совместную работу `UserWriter` и `UserReader`. У каждого метода своя метка `@pytest.mark.integration`.

Оба теста интерфейсов прошли 14.12.2026 в Ubuntu с Python 3.12.3 на базе коммита `eea3c8b`, до переноса файла в `tests/automated/`. Чтобы запустить только эти два теста, выполните `python -B -m pytest tests/automated/test_integration_interfaces.py -q`. Отдельный [сквозной автотест](automated/test_cli_publication.py) проверяет поиск через общее меню после перезапуска приложения.

## ПЗ № 8. Локальные прогоны и проверка ветки

При исходном локальном прогоне 14.12.2026 в Ubuntu (WSL 2) с Python 3.12.3 и pytest 9.2.0 проверялась рабочая копия `veronika` на базе `eea3c8b`.

| Набор | Прошло в исходном прогоне |
| --- | ---: |
| Полный | 63 |
| Smoke | 4 |
| Без smoke | 59 |
| Интеграционный | 2 |

В полном прогоне и прогоне без smoke прошли также 23 подпроверки. Удалённый [Feature tests для коммита 19796a1](https://github.com/donsgipsy/library-university/actions/runs/49303107094) завершился успешно. Актуальные локальные результаты приведены в [разделе запуска](#запуск-автотестов).

## ПЗ № 9. Запуск автоматических тестов в Docker

Соберите тестовый образ из корня репозитория. [`Dockerfile.test`](../Dockerfile.test) устанавливает зависимости отдельно от рабочего образа приложения.

```sh
docker build -f Dockerfile.test -t library-university:test .
docker run --rm library-university:test
docker run --rm library-university:test python -m pytest -m smoke -q
```

В исходном прогоне ПЗ № 9 прошли 63 теста и 23 подпроверки. При пересборке с расширенным набором на Linux, Python 3.12.16 и pytest 9.2.0 прошли 64 теста и 23 подпроверки, включая 9 smoke-тестов. Отдельная команда ниже проверяет передачу кода выхода от процесса внутри контейнера. Она завершается с кодом `1`.

```sh
docker run --rm library-university:test python -c "import sys; sys.exit(1)"
```
