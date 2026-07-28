import psycopg2
import dotenv
import os

create_file = "./seed_db/create.sql"
insert_folder = "./seed_db/insert/"
seed_files =  ({"artists.sql":"artist",    "pokedex.sql":"pokedex","evolution.sql":"evolutions",    "set.sql":"set_released", "printed.sql":"printed"}
)

def run_sql_file(cursor, path):
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
        cursor.execute(sql)
        
def get_rows(cursor, table):
    sql = f"SELECT COUNT(*) FROM {table};"
    cursor.execute(sql)
    count = cursor.fetchone()[0]
    return count

def seed():
    conn_str = "dbname=pokedb user=postgres password=password host=localhost port=5432"

    conn = psycopg2.connect(conn_str)
    conn.autocommit = True
    cur = conn.cursor()

    print("Running create.sql...")
    run_sql_file(cur, create_file)

    print("Running seed files...")
    for filename, table in seed_files.items():
        try:
            full_path = os.path.join(insert_folder, filename)
            print(f" → {filename}")
            run_sql_file(cur, full_path)
            print(f"\tSuccessfully added {get_rows(cur, table)} records")
        except Exception as e:
            print(f'Error at {filename}: {str(e)}')

    cur.close()
    conn.close()
    print("Done seeding database.")

seed()

