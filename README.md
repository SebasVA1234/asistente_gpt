# AsistenteGPT

Proyecto FastAPI para extraer texto de PDFs, DOCX y XLSX  
y dejar los `.txt` listos para alimentar un LLM.

## Estructura

- `app/`  
  - `controllers/`  
  - `services/`  
  - `templates/`  
- `raw_data/`  
- `vector_store/`  
- `main.py`  
- `start.sh`  
- `.env`, `pyproject.toml`, etc.

## Instalación

```bash
poetry install
cp .env.example .env       # y rellena tus claves y rutas
chmod +x start.sh
./start.sh


Uso
Abre tu navegador en http://localhost:10000/

Haz clic en Load Data

Revisa vector_store/ para ver los .txt generados