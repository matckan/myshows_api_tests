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
| `allure-report/` | папка | сгенерированные HTML отчеты Allure (не включено в git) |
| `allure-results/` | папка | сырые результаты тестов для Allure (не включено в git) |

# Тестируемые endpoints
POST /api/v1/series - создание фильма/сериала

GET /api/v1/series - получение списка фильмов/сериалов

GET /api/v1/series/id - получение списка фильмов/сериалов по id

## Установка

```bash
pip install -r requirements.txt
```
## Allure отчеты

### Логирование API вызовов
Каждый API вызов автоматически логируется в Allure отчет с деталями:
- URL запроса
- Метод (GET/POST/PATCH и т.д.)
- Заголовки запроса
- Тело запроса (если есть)
- Код ответа (HTTP status)
- Заголовки ответа
- Тело ответа

### Декораторы Allure:
- `@allure.suite("Название сюита")` - группировка тестов в отчете
- `@allure.title("Человекочитаемое название теста")` - название теста в отчете
- `@allure.step("Описание шага")` - детализация шагов теста

### Генерация отчетов

### Запуск тестов с генерацией Allure результатов:
```bash
pytest --alluredir=./allure-results
```
### Генерация HTML отчета:
# Создать единый HTML файл
allure generate --clean --single-file allure-results/

# Или запустить локальный сервер
allure serve allure-results/

### Запуск тестов:
# Все тесты
pytest

# С генерацией Allure результатов
pytest --alluredir=./allure-results

# Конкретный класс тестов
pytest tests/test_pokemonbattle_api.py::TestGetTrainers

# По маркерам
pytest -m "negative"

### Генерация и просмотр отчетов:
# Генерация отчета
allure generate --clean --single-file allure-results/

# Просмотр в браузере
allure open allure-report/

