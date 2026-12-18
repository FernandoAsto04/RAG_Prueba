import psycopg
import os
import dotenv

dotenv.load_dotenv()

def llamar_credenciales():
    credentials = (
        f"dbname={os.getenv('DBNAME')} "
        f"user={os.getenv('USER')} "
        f"password={os.getenv('PASSWORD')} "
        f"host={os.getenv('DBHOST')} "
        f"port={os.getenv('DBPORT')}"
    )
    return credentials

def conexion_pg():
    conexion = psycopg.connect(llamar_credenciales())
    return conexion

def init_db(dim):
    with conexion_pg() as conn:
        with conn.cursor() as cur:
            cur.execute('''CREATE EXTENSION IF NOT EXISTS vector''')
            cur.execute(f'''CREATE TABLE IF NOT EXISTS Prueba(
                id SERIAL PRIMARY KEY,
                fuente TEXT NOT NULL,
                pagina INTEGER NOT NULL,
                chunk_index INTEGER NOT NULL,
                contenido TEXT NOT NULL,
                embedding vector({int(dim)}) NOT NULL,
                UNIQUE (fuente, pagina, chunk_index)
                )'''
            )
            cur.execute('''
                CREATE INDEX IF NOT EXISTS ids_chunks_embedding ON Prueba USING hnsw (embedding vector_cosine_ops)
            ''')
    print("Tablas creadas")