import requests
import pytest
import psycopg2 as psycopg
from config.api_config import BASE_URL
from data.api_constants import NAME, PHOTO, RATING, STATUS, REVIEW
from config.api_config import test_data
from helpers.file_helpers import load_yaml
from jsonschema import validate


@pytest.fixture
def session():
    session = requests.Session()
    return session


class TestMyShowsAPI:
    def test_create_series(self, session):
        headers =  {
                    'content-type': 'application/json'
                    }
        response = session.post(BASE_URL + 'api/v1/series', headers=headers,
                                json=  {
                                    "name": NAME,
                                    "photo": PHOTO,
                                    "rating": RATING,
                                    "status": STATUS,
                                    "review": REVIEW
                                        }
                                )
        assert response.status_code == 201
        response = response.json()
        assert response["name"] == NAME

    @pytest.mark.parametrize("setup_test_data",[
        None,
        "insert_film.sql",
        "insert_3_films.sql"
        ], indirect=True
                             )
    def test_get_series(self, session, setup_test_data):
        headers = {
            'content-type': 'application/json'
        }
        response = session.get(BASE_URL + 'api/v1/series', headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == setup_test_data, f"API вернул {len(data)} элементов, ожидалось {setup_test_data}"

        template = load_yaml("series_get.yml")
        validate(data, template)


    @pytest.mark.parametrize("field_name, new_value", test_data)
    def test_put_series_by_id(self, session, create_and_delete_film, field_name, new_value,db_connection):

        film_id, film_data = create_and_delete_film
        film_data[field_name] = new_value
        headers = {
            'content-type': 'application/json'
        }
        response = session.put(BASE_URL + 'api/v1/series/' + str(film_id), headers=headers,
                               json=film_data)

        assert response.status_code == 200, f"PUT failed: {response.text}"
        response_get = session.get(BASE_URL + 'api/v1/series/' + str(film_id), headers=headers) # в задании сказано смотреть в базу, но ты сказал юзать базу плохая практика и я реализовал проверку через ручку get по id
        assert response_get.status_code == 200
        response_data = response_get.json()
        assert response_data[field_name] == new_value

        # проверка через БД как по заданию (но 1 тест будет падать из-за разных валидаций которые я подсвечивал в чате (assert 'watching' == 'Смотрю'))
        # with db_connection.cursor() as cursor:
        #     cursor.execute(f"SELECT {field_name} FROM public.series WHERE id = %s", (film_id,))
        #     db_value = cursor.fetchone()[0]
        #
        #     assert db_value == new_value



