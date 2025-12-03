# MyShows API Tests
Проект автоматизированного тестирования API сервиса My Shows - сервиса для ведения рейтинга фильмов/сериалов.

# Структура проекта

| Путь | Тип | Описание |
|------|-----|----------|
| `.gitignore` | файл | Игнорируемые файлы |
| `README.md` | файл | Документация |
| `requirements.txt` | файл | Зависимости Python |
| `conftest.py` | файл | Фикстуры Pytest |
| `config/` | папка | Конфигурационные файлы |
| `config/api_config.py` | файл | Настройки API |
| `data/` | папка | Тестовые данные |
| `data/api_constants.py` | файл | Константы для тестов |
| `data/insert_film.sql` | файл | SQL-скрипт для создания одного фильма |
| `data/insert_3_films.sql` | файл | SQL-скрипт для создания трёх фильмов |
| `helpers/` | папка | Вспомогательные функции |
| `helpers/file_helpers.py` | файл | Утилиты для работы с файлами |
| `schemas/` | папка | JSON-схемы |
| `schemas/series_get.yml` | файл | schema ручки get /api/v1/series |
| `tests/` | папка | Тестовые сценарии |
| `tests/test_myshows_api.py` | файл | Тесты API endpoints |

# Тестируемые endpoints
POST /api/v1/series - создание фильма/сериала

GET /api/v1/series - получение списка фильмов/сериалов

GET /api/v1/series/id - получение списка фильмов/сериалов по id

## Установка

```bash
pip install -r requirements.txt
