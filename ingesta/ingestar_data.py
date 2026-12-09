from pypdf import PdfReader
from model2vec import StaticModel


model=StaticModel.from_pretrained("minishlab/blink-8M")
reader = PdfReader("./data/Cuy-raza-peru.pdf")

def leer_trozear():
    fragmentos = []
    tamano_chunk=500
    overlap=80
    for page in reader.pages:
        enumerate(reader.pages,start=1)
        texto = page.extract_text()

        inicio=0
        while inicio < len(texto):
            fin = inicio + tamano_chunk
            contenido = texto[inicio:fin]
            fragmentos.append({
                "fuente": "Cuy-raza-peru.pdf",
                "pagina": page,
                "contenido": contenido
            })
            inicio += tamano_chunk - overlap
    print("Se terminó con el proceso de chunking")
    return fragmentos 


def ingestar():
    fragmentos = leer_trozear()
    print("Se crearon los fragmentos")
    textos = [f["contenido"] for f in fragmentos]
    model.encode(textos)
    print(f"dimensión de los vectores generados: {model.dim}")


