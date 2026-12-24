# library-university

Учебный проект портала образовательных материалов. Текущая сборка ПЗ № 9 объединяет закладки, регистрацию, каталог и публикацию материалов в одном консольном приложении.

## Запуск опубликованного образа

Понадобится Docker с поддержкой контейнеров Linux. Команда скачает образ из GitHub Container Registry при первом запуске. Два именованных тома сохраняют закладки и каталог между контейнерами.

```sh
docker run --rm -it --platform linux/amd64 -v library-bookmarks:/data -v library-catalog:/app/modules/material-catalog ghcr.io/donsgipsy/library-university@sha256:c959786a702a0b763ddb45b99ba0fb211cbb282f87aacc1dc25f7b58d47cef38
```

Выберите `0`, чтобы выйти. Подробности о версиях образа, томах и повторной проверке приведены в [инструкции по Docker](projects/docs/docker-delivery.md). [Пакет в GHCR](https://github.com/donsgipsy/library-university/pkgs/container/library-university) · [Прогон публикации](https://github.com/donsgipsy/library-university/actions/runs/51323960686)

## Запуск из исходников

Из корня репозитория запустите приложение с Python 3.12. Достаточно стандартной библиотеки.

```sh
python -B integration/app.py
```

Закладки сохраняются в SQLite, опубликованные материалы — в JSON-каталоге. Данные демонстрационной регистрации и черновики живут до завершения процесса. Команды локальной сборки и проверок приведены в [инструкции по программной части](projects/README.md).

## Материалы проекта

- [Общий отчёт по ПЗ № 1–9](docs/README.md)
- [Программная часть](projects)
- [Интеграционная сборка](integration/README.md)
- [Модули](modules)
- [Проверки и тесты](tests)
- [Команда и роли](teams)
- [Исходные материалы](source_material)

## Правила работы

С правилами внесения изменений, ветвления и проверки можно ознакомиться в файле [CONTRIBUTING.md](CONTRIBUTING.md).

## Ссылка на репозиторий

[library-university на GitHub](https://github.com/donsgipsy/library-university)
