import os
import json
from pathlib import Path
import openai

# Carga tu API key desde .env
openai.api_key = os.getenv("OPENAI_API_KEY")
if not openai.api_key:
    raise RuntimeError("OPENAI_API_KEY no está definida en tu entorno")

def vectorize_document(txt_path: Path) -> Path:
    """
    Lee el .txt en txt_path, genera su embedding con la nueva API v1.x
    y lo guarda como .json junto al .txt.
    """
    # 1) Leer el contenido del TXT
    text = txt_path.read_text(encoding="utf-8", errors="ignore")

    # 2) Llamar al endpoint de embeddings
    resp = openai.embeddings.create(
        model="text-embedding-ada-002",
        input=text
    )

    # 3) Extraer el vector (lista de floats)
    embedding = resp["data"][0]["embedding"]

    # 4) Guardar embedding como JSON en el mismo directorio
    json_path = txt_path.with_suffix(".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(embedding, f)

    return json_path
