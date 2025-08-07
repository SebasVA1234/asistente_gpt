from fastapi import APIRouter
from app.services.doc_converter import process_all_documents

router = APIRouter()

@router.post("/load")
async def load_data():
    """
    Procesa todos los archivos de raw_data y devuelve:
      - count: número de .txt generados
      - failed: lista de rutas relativas de archivos que no se pudieron procesar
    """
    try:
        count, failed = process_all_documents()
        return {
            "success": True,
            "count": count,
            "failed": failed
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
