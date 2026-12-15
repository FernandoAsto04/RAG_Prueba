from google import genai
import dotenv
import os
from agent.retriever import recuperar_contexto
from google.genai import types

dotenv.load_dotenv()
api=os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api)

SYSTEM_INSTRUCTION = (
    "Eres un asistente especializado en crianza, manejo y razas de cuyes en el Perú. "
    "Responde de forma clara, precisa y en español basándote únicamente en los fragmentos "
    "de contexto proporcionados. Si la información no aparece en el contexto, indícalo "
    "explícitamente sin inventar datos."
)

def formatear_contexto(fragmentos: list[dict]) -> str:
    bloques = []
    for idx, frag in enumerate(fragmentos, start=1):
        bloques.append(
            f"[Fragmento {idx} | Fuente: {frag['fuente']} | Página: {frag['pagina']} | "
            f"Similitud: {frag['similitud']}]\n{frag['contenido']}"
        )
    return "\n\n---\n\n".join(bloques)

def llamar_agent(pregunta: str, top_k: int = 4) -> dict:
    """
    Ejecuta el flujo RAG sin guardrails:
    1. Recupera los fragmentos relevantes desde PostgreSQL.
    2. Construye el prompt con el contexto y la pregunta.
    3. Consulta Gemini mediante client.interactions.create y retorna respuesta + fuentes.
    """
    fragmentos = recuperar_contexto(pregunta, top_k=top_k)

    if not fragmentos:
        return {
            "respuesta": (
                "No se encontraron fragmentos en la base de datos. "
                "Ejecuta primero la ingesta de datos desde main.py."
            ),
            "fuentes": [],
        }

    contexto_texto = formatear_contexto(fragmentos)
    prompt = (
        f"CONTEXTO RECUPERADO:\n{contexto_texto}\n\n"
        f"PREGUNTA DEL USUARIO:\n{pregunta}"
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
            ),
        )
        return {
            "respuesta": response.text,
            "fuentes": fragmentos,
        }

    except Exception as e:
        mensaje = "Modelo con alta demanda"
        return {
            "respuesta": mensaje,
            "fuentes": [],
        }