import os
import shutil
import warnings
from pathlib import Path
import pdfplumber
from docx import Document
import pandas as pd

# Suprime los warnings de openpyxl sobre estilos desconocidos
warnings.filterwarnings(
    "ignore",
    message="Unknown extension is not supported and will be removed",
    module="openpyxl"
)

RAW_DATA_DIR = Path(os.getenv("RAW_DATA_DIR", "raw_data"))
VECTOR_STORE_DIR = Path(os.getenv("VECTOR_STORE_DIR", "vector_store"))
SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".xlsx", ".txt"}

def extract_text(file_path: Path) -> str | None:
    ext = file_path.suffix.lower()
    try:
        if ext == ".pdf":
            parts = []
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        parts.append(text)
            return "\n".join(parts)

        if ext == ".docx":
            doc = Document(str(file_path))
            return "\n".join(p.text for p in doc.paragraphs)

        if ext == ".xlsx":
            sheets = pd.read_excel(str(file_path), sheet_name=None)
            parts = []
            for name, df in sheets.items():
                parts.append(f"--- Hoja: {name} ---\n")
                parts.append(df.to_csv(index=False))
            return "\n".join(parts)

        # .txt
        return file_path.read_text(encoding="utf-8", errors="ignore")

    except Exception as e:
        # fallo al leerlo
        print(f"Warning: no se pudo leer {file_path}: {e}")
        return None

def process_all_documents() -> tuple[int, list[str]]:
    """
    1) Limpia/crea VECTOR_STORE_DIR
    2) Recorre RAW_DATA_DIR y extrae texto de los archivos soportados
       - Si extract_text retorna None, añade la ruta a failed
    3) Guarda cada texto como .txt en vector_store, manteniendo la jerarquía
    4) Devuelve (count, failed)
    """
    # Reinicia carpeta de destino
    if VECTOR_STORE_DIR.exists():
        shutil.rmtree(VECTOR_STORE_DIR)
    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

    total = 0
    failed: list[str] = []

    for src in RAW_DATA_DIR.rglob("*"):
        if not src.is_file(): 
            continue
        ext = src.suffix.lower()
        if ext not in SUPPORTED_EXTENSIONS:
            continue

        text = extract_text(src)
        if text is None:
            failed.append(str(src.relative_to(RAW_DATA_DIR)))
            continue

        # guarda el .txt
        rel = src.relative_to(RAW_DATA_DIR)
        dst_dir = VECTOR_STORE_DIR / rel.parent
        dst_dir.mkdir(parents=True, exist_ok=True)
        txt_path = dst_dir / f"{src.stem}.txt"
        txt_path.write_text(text, encoding="utf-8")
        total += 1

    return total, failed
