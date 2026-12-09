import psycopg
import os
import dotenv

dotenv.load_dotenv()
credentials = (
    f"dbname={os.getenv('DBNAME')} "
    f"user={os.getenv('USER')} "
    f"password={os.getenv('PASSWORD')}"
)


def conexion_pg():
    with psycopg.connect(credentials) as conn:
        with conn.cursor() as cur:
            cur.execute('''CREATE EXTENSION IF NOT EXISTS vector''')
            cur.execute('''
                CREATE TABLE IF NOT EXISTS Prueba ()
            ''')
            print("Conexión exitosa")

