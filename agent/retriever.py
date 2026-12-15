from ingesta.ingestar_data import cargar_modelo
from sql.init_pgvector import conexion_pg

def recuperar_contexto(pregunta: str, top_k: int = 4) ->list[dict]:

    modelo = cargar_modelo()
    vector_pregunta = modelo.encode(pregunta)
    vector_str = str(vector_pregunta.tolist())

    query = '''
    SELECT
        fuente, 
        pagina,
        contenido,
        1-(embedding<=>%s::vector) AS similitud
    FROM Prueba
    ORDER BY embedding <=> %s::vector ASC
    LIMIT %s
    '''

    with conexion_pg() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (vector_str, vector_str, top_k))
            filas = cur.fetchall()

    resultados = [
        {
            "fuente": fila[0],
            "pagina": fila[1],
            "contenido": fila[2],
            "similitud": round(float(fila[3]), 4),
        }
        for fila in filas
    ]
    return resultados
