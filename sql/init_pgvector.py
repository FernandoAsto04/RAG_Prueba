import psycopg

def conexion_pg():
    with psycopg.connect() as conn:
        with conn.cursor() as cur:
            cur.execute('''CREATE EXTENSION IF NOT EXISTS vector''')
            cur.execute('''
                CREATE TABLE IF NOT EXISTS Prueba ()
            ''')
            print("Conexión exitosa")

conexion_pg()