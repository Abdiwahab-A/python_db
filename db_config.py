import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB = {
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "host": os.getenv("DB_HOST"),
    "password": os.getenv("DB_PASS"),
    "port": os.getenv("DB_PORT"),
}
if not all(DB.values()):
    raise ValueError("Missing database credentials")


def get_connection():
    return psycopg2.connect(**DB)
