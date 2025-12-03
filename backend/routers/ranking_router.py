from fastapi import APIRouter
from backend.services.ranking_service import gerar_ranking_from_folder
import os

router = APIRouter(prefix="/ranking", tags=["ranking"])

UPLOAD_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "uploads"))

@router.get("/from-uploads")
def ranking_from_uploads():
    ranking = gerar_ranking_from_folder(UPLOAD_DIR)
    return {"ranking": ranking}
