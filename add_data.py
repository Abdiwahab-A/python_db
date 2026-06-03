from db_config import get_connection

sql = """
INSERT INTO students(name,city,score)
VALUES(%s,%s,%s)
RETURNING id;
"""

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(sql, ("Abdi", "eldoret", 80))
        new_id = cur.fetchone()[0]
        conn.commit()
        print(f"added student id={new_id}")
