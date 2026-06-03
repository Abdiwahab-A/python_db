from db_config import get_connection

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS students(
            id serial PRIMARY KEY,
            name varchar(100) not null,
            city varchar(100),
            score numeric
            )
            """
        )
print("table students created succesfully")
