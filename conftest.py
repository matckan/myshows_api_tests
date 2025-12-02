import psycopg2 as psycopg
import pytest
from helpers.file_helpers import load_sql

@pytest.fixture(scope="session")
def db_connection():
    print("Идет подключение в БД...")
    connection = psycopg.connect(
        host="127.0.0.1",
        user="postgres",
        password="123456",
        database="my-shows-rating",
        port=5432
    )
    yield connection
    print("Закрытие соединения...")
    connection.close()



@pytest.fixture
def db_cursor(db_connection):
    cursor = db_connection.cursor()
    yield cursor
    cursor.close()


@pytest.fixture
def create_and_delete_film(db_connection):
    with db_connection.cursor() as cursor:
        cursor.execute("delete from public.series where name = 'Аватар'")
        db_connection.commit()

    sql_content = load_sql("insert_film.sql")

    with db_connection.cursor() as cursor:
        cursor.execute(sql_content)
        db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute("select id from public.series where name = 'Аватар'")
        result = cursor.fetchone()
        film_id = result[0] if result else None

    yield film_id

    with db_connection.cursor() as cursor:
        cursor.execute("delete from public.series where id = %s", (film_id,))
        db_connection.commit()








