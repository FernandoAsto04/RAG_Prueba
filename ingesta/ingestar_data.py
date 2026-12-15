from pypdf import PdfReader
from model2vec import StaticModel
from sql.init_pgvector import conexion_pg, init_db
from functools import lru_cache

@lru_cache(maxsize=1)
def cargar_modelo():
    model = StaticModel.from_pretrained("minishlab/blink-multilingual-64M")
    return model

def leer_trozear():
    reader = PdfReader("./data/Cuy-raza-peru.pdf")

    fragmentos = []
    tamano_chunk=500
    overlap=80
    
    for num_pagina, page in enumerate(reader.pages,start=1):
        texto = page.extract_text()
        if not texto:
            continue

        inicio=0
        chunk_index = 1
        while inicio < len(texto):
            fin = inicio + tamano_chunk
            contenido = texto[inicio:fin]
            fragmentos.append({
                "fuente": "Cuy-raza-peru.pdf",
                "pagina": num_pagina,
                "contenido": contenido,
                "chunk_index": chunk_index
            })
            
            inicio += tamano_chunk - overlap
            chunk_index += 1

    print("Se terminó con el proceso de chunking")
    return fragmentos 

def ingestar():
    model = cargar_modelo()
    init_db(model.dim)

    fragmentos = leer_trozear()
    if not fragmentos:
        print("No se encontraron fragmentos por incrustar")
        return

    print("Se crearon los fragmentos")
    textos = [f["contenido"] for f in fragmentos]
    vectores = model.encode(textos)
    print(f"dimensión de los vectores generados: {model.dim}")

    filas = [
        (
            f["fuente"],
            f["pagina"],
            f["chunk_index"],
            f["contenido"],
            str(vec.tolist()),
        )
        for f, vec in zip(fragmentos, vectores)
    ]

    insertar(filas)


def insertar(filas):
    with conexion_pg() as conn:
        with conn.cursor() as cur:
            cur.executemany(
                '''
                INSERT INTO Prueba (fuente, pagina, chunk_index, contenido, embedding)
                VALUES (%s, %s, %s, %s, %s::vector)
                ON CONFLICT (fuente, pagina, chunk_index) DO UPDATE
                SET contenido = EXCLUDED.contenido,
                    embedding = EXCLUDED.embedding
                ''',
                filas,
            )

    print(f"Se guardaron {len(filas)} fragmentos en la DB de PostgreSQL")