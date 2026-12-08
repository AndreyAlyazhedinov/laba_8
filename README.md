# Лабораторная работа № 8. Экосистемы Python

Дисциплина «Методы и технологии программирования». Вариант 1.

## Установка

Нужны Python 3.11 или новее и Poetry 2.x. Если Poetry ещё не установлен, его можно установить командой `python -m pip install "poetry>=2,<3"`. Затем из папки «лаба 8» выполните:

```powershell
poetry install
```

Poetry устанавливает проект и зависимости из `poetry.lock`.

Если в локальной копии есть папка `.poetry-tools`, команды ниже можно выполнить через `.\.poetry-tools\Scripts\poetry.exe` вместо `poetry`.

## Тесты

```powershell
poetry run pytest
```

Тесты в `tests/test_converter.py` проверяют перевод единиц, нулевое значение и обработку некорректного ввода.

## CLI

```powershell
poetry run lab8-convert 1.5 km m
poetry run lab8-convert --help
```

Первая команда выводит `1500 m`. Допустимые единицы: `mm` (миллиметры), `cm` (сантиметры), `m` (метры), `km` (километры).

## Микросервис

```powershell
poetry run uvicorn mitp_lab8.api:app
```

Откройте [Swagger UI](http://127.0.0.1:8000/docs) или [вызовите GET /convert с примером](http://127.0.0.1:8000/convert?value=1.5&source=km&target=m). В ответе будет:

```json
{"value":1500.0,"unit":"m"}
```

Недопустимая единица или отрицательное значение приводят к HTTP 422. Сервер останавливается по `Ctrl+C`.

## Выполнение варианта

| Задание | Где находится |
| --- | --- |
| Среднее № 1. Создать проект Poetry | `pyproject.toml`, `poetry.lock` |
| Среднее № 3. Написать функцию и тест pytest | `convert_length()` в `converter.py` и `tests/test_converter.py` |
| Среднее № 5. Структурировать проект с папкой `src` | `src/mitp_lab8/` |
| Повышенное № 1. Реализовать мини-микросервис FastAPI | `src/mitp_lab8/api.py`, маршрут `/convert` |
| Повышенное № 4. Создать CLI-утилиту с Poetry | Команда `lab8-convert` из секции `[project.scripts]` |

CLI и микросервис используют одну функцию `convert_length()` из `src/mitp_lab8/converter.py`.
