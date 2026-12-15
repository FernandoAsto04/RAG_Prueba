import argparse
from ingesta.ingestar_data import ingestar
from agent.agent import llamar_agent


def iniciar_chat():
    print("Chat RAG de Cuyes iniciado. Escribe 'salir' para terminar.\n")
    while True:
        pregunta = input("Tú: ").strip()
        if not pregunta:
            continue
        if pregunta.lower() in {"salir", "exit", "quit"}:
            print("¡Hasta luego!")
            break

        resultado = llamar_agent(pregunta)
        print(f"\nAsistente:\n{resultado['respuesta']}\n")

        if resultado["fuentes"]:
            print("Fuentes:")
            for f in resultado["fuentes"]:
                print(f"  - {f['fuente']} | Pág. {f['pagina']} | Similitud: {f['similitud']}")
            print()


def main():
    parser = argparse.ArgumentParser(description="CLI del sistema RAG de Cuyes")
    parser.add_argument(
        "accion",
        choices=["ingest", "chat"],
        help="Acción a ejecutar: 'ingest' para cargar el PDF o 'chat' para consultar",
    )
    args = parser.parse_args()

    if args.accion == "ingest":
        ingestar()
    elif args.accion == "chat":
        iniciar_chat()


if __name__ == "__main__":
    main()