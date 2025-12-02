import requests
import pytest
from config.api_config import BASE_URL
from data.api_constants import NAME, PHOTO, RATING, STATUS, REVIEW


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

    def test_get_series(self, session, create_and_delete_film):

        film_id = create_and_delete_film
        headers = {
            'content-type': 'application/json'
        }
        response = session.get(BASE_URL + 'api/v1/series', headers=headers)

        assert response.status_code == 200
        response_data = response.json()
        response_list = response_data[0]

        assert response_list["name"] == NAME, f"Ожидалось имя '{NAME}', получено '{response_list.get('name')}'"
        assert response_list["id"] == film_id


