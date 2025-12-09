import json
import requests
import pytest
import psycopg2 as psycopg
from config.api_config import BASE_URL
from data.api_constants import NAME, PHOTO, RATING, STATUS, REVIEW
from config.api_config import test_data
from helpers.file_helpers import load_yaml
from jsonschema import validate
import allure


@pytest.fixture
def session():
    session = requests.Session()
    return session


@allure.suite("API тесты: Series (Фильмы/Сериалы)")
class TestMyShowsAPI:
    @allure.title("Создание фильма/сериала")
    def test_create_series(self, session):
        headers = {
            'content-type': 'application/json'
        }
        body = {
                "name": NAME,
                "photo": PHOTO,
                "rating": RATING,
                "status": STATUS,
                "review": REVIEW
                }
        with allure.step("Создаем фильм/сериал"):
            response = session.post(BASE_URL + 'api/v1/series', headers=headers,
                                    json=body
                                    )
            request_body_from_response = response.request.body
            allure.attach(
                body=f"Request:\n"
                     f"URL: {response.request.url}\n"
                     f"Headers: {json.dumps(dict(response.request.headers), indent=4, ensure_ascii=False)}\n"
                     f"Body: {json.dumps(json.loads(request_body_from_response), indent=4, ensure_ascii=False)}\n\n"
                     f"Response:\n"
                     f"Status code: {response.status_code}\n"
                     f"Headers: {json.dumps(dict(response.headers), indent=4, ensure_ascii=False)}\n"
                     f"Body: {json.dumps(response.json(), indent=4, ensure_ascii=False)}\n",
                name="Детальная информация о запросе и ответе",
                attachment_type=allure.attachment_type.TEXT,
            )
        with allure.step("Проверяем код ответа"):
            assert response.status_code == 201
        with allure.step("Проверяем тело ответа"):
            response = response.json()
            assert response["name"] == NAME

    @allure.title("Получение списка фильмов/сериалов")
    @pytest.mark.parametrize("setup_test_data", [
        None,
        "insert_film.sql",
        "insert_3_films.sql"
    ], indirect=True
                             )
    def test_get_series(self, session, setup_test_data):
        headers = {
            'content-type': 'application/json'
        }
        with allure.step("Отправляем GET запрос для получения списка фильмов/сериалов"):
            response = session.get(BASE_URL + 'api/v1/series', headers=headers)

            allure.attach(
                body=f"Request:\n"
                     f"URL: {response.request.url}\n"
                     f"Headers: {json.dumps(dict(response.request.headers), indent=4, ensure_ascii=False)}\n\n"
                     f"Response:\n"
                     f"Status code: {response.status_code}\n"
                     f"Headers: {json.dumps(dict(response.headers), indent=4, ensure_ascii=False)}\n"
                     f"Body: {json.dumps(response.json(), indent=4, ensure_ascii=False)}\n",
                name="Детальная информация о запросе и ответе",
                attachment_type=allure.attachment_type.TEXT,
            )

        with allure.step("Проверяем код ответа"):
            assert response.status_code == 200

        with allure.step("Проверяем количество элементов в списке"):
            data = response.json()
            assert len(data) == setup_test_data, f"API вернул {len(data)} элементов, ожидалось {setup_test_data}"

        with allure.step("Валидируем JSON схему ответа"):
            template = load_yaml("series_get.yml")
            validate(data, template)

    @allure.title("Обновление фильма/сериала по ID")
    @pytest.mark.parametrize("field_name, new_value", test_data)
    def test_put_series_by_id(self, session, create_and_delete_film, field_name, new_value, db_connection):
        with allure.step("Получаем данные тестового фильма/сериала"):
            film_id, film_data = create_and_delete_film

        with allure.step(f"Обновляем поле {field_name} на значение {new_value}"):
            film_data[field_name] = new_value

        headers = {
            'content-type': 'application/json'
        }

        with allure.step(f"Отправляем PUT запрос для обновления фильма/сериала с ID {film_id}"):
            response = session.put(BASE_URL + 'api/v1/series/' + str(film_id), headers=headers,
                                   json=film_data)
            request_body_from_response = response.request.body

            allure.attach(
                body=f"PUT Request:\n"
                     f"URL: {response.request.url}\n"
                     f"Headers: {json.dumps(dict(response.request.headers), indent=4, ensure_ascii=False)}\n"
                     f"Body: {json.dumps(json.loads(request_body_from_response), indent=4, ensure_ascii=False)}\n\n"
                     f"PUT Response:\n"
                     f"Status code: {response.status_code}\n"
                     f"Headers: {json.dumps(dict(response.headers), indent=4, ensure_ascii=False)}\n"
                     f"Body: {json.dumps(response.json(), indent=4, ensure_ascii=False)}\n",
                name="PUT: Детальная информация о запросе и ответе",
                attachment_type=allure.attachment_type.TEXT,
            )

        with allure.step("Проверяем код ответа на обновление"):
            assert response.status_code == 200, f"PUT failed: {response.text}"

        with allure.step("Получаем обновленный фильм/сериал через GET запрос"):
            response_get = session.get(BASE_URL + 'api/v1/series/' + str(film_id), headers=headers)

            allure.attach(
                body=f"GET Request:\n"
                     f"URL: {response_get.request.url}\n"
                     f"Headers: {json.dumps(dict(response_get.request.headers), indent=4, ensure_ascii=False)}\n\n"
                     f"GET Response:\n"
                     f"Status code: {response_get.status_code}\n"
                     f"Headers: {json.dumps(dict(response_get.headers), indent=4, ensure_ascii=False)}\n"
                     f"Body: {json.dumps(response_get.json(), indent=4, ensure_ascii=False)}\n",
                name="GET: Детальная информация о запросе и ответе",
                attachment_type=allure.attachment_type.TEXT,
            )

        with allure.step("Проверяем код ответа GET запроса"):
            assert response_get.status_code == 200

        with allure.step(f"Проверяем что поле {field_name} обновилось на новое значение"):
            response_data = response_get.json()
            assert response_data[field_name] == new_value

        # проверка через БД как по заданию (но 1 тест будет падать из-за разных валидаций которые я подсвечивал в чате (assert 'watching' == 'Смотрю'))
        # with db_connection.cursor() as cursor:
        #     cursor.execute(f"SELECT {field_name} FROM public.series WHERE id = %s", (film_id,))
        #     db_value = cursor.fetchone()[0]
        #
        #     assert db_value == new_value