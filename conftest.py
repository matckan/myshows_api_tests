import psycopg2 as psycopg
import pytest
from helpers.file_helpers import load_sql
from pathlib import Path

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
    test_film_name = 'Аватар'
    with db_connection.cursor() as cursor:
        cursor.execute("delete from public.series where name = %s", (test_film_name,))
        db_connection.commit()

    sql_content = load_sql("insert_film.sql")
    with db_connection.cursor() as cursor:
        cursor.execute(sql_content)
        db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute("select id, name, photo, rating, status, review from public.series where name = %s", (test_film_name,))
        result = cursor.fetchone()

        film_id = result[0] if result else None

        film_data = {
            "name": result[1],
            "photo": result[2],
            "rating": int(result[3]) if result[3] is not None else None,
            "status": "Посмотрел",
            "review": result[5]
        }

    yield film_id, film_data

    with db_connection.cursor() as cursor:
        cursor.execute("delete from public.series where id = %s", (film_id,))
        db_connection.commit()

@pytest.fixture
def setup_test_data(request, db_connection):
    with db_connection.cursor() as cursor:
        cursor.execute("delete from public.series")
        db_connection.commit()

    sql_filename = request.param if hasattr(request, "param") else None

    if sql_filename is not None:
        sql_content = load_sql(sql_filename)
        with db_connection.cursor() as cursor:
            cursor.execute(sql_content)
            db_connection.commit()

    with db_connection.cursor() as cursor:
        cursor.execute("select count(*) from public.series")
        count = cursor.fetchone()[0]

    yield count

    with db_connection.cursor() as cursor:
        cursor.execute("delete from public.series")
        db_connection.commit()












