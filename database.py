from contextlib import contextmanager
import os
import pymysql
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor,
    )


@contextmanager
def managed_connection(write=False):
    connection = None

    try:
        connection = get_connection()
        yield connection

    except pymysql.MySQLError:
        if write and connection is not None:
            connection.rollback()
        raise

    finally:
        if connection is not None:
            connection.close()
