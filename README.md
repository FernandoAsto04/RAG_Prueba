Creación Venv <br>
python -m venv .venv

Activación Venv <br>
.\.venv\Scripts\Activate.ps1

Instalación librerías <br>
pip install -r requirements.txt

Ingesta de datos del PDF <br>
python main.py ingest

Activar Chat de consultas <br>
python main.py chat

Construcción de la imagen y levantar PostgreSQL + PGVector <br>
docker compose up -d --build db

Ejecución de la ingesta del PDF dentro del contenedor <br>
docker compose run --rm app python main.py ingest

Iniciar el chat interactivo en la consola <br>
docker compose run --rm app python main.py chat

Campos del .env <br>
GEMINI_API_KEY<br>
DBNAME<br>
USER<br>
PASSWORD<br>
DBHOST<br>
DBPORT<br>
