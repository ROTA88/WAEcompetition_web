# backend/routers/igc_router.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from backend.igc.igc_reader import analisar_igc
import os

router = APIRouter(prefix="/igc", tags=["igc"])

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_igc(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".igc"):
        raise HTTPException(status_code=400, detail="Somente arquivos .igc são aceitos")

    save_path = os.path.join(UPLOAD_DIR, file.filename)
    contents = await file.read()
    with open(save_path, "wb") as f:
        f.write(contents)

    try:
        resumo = analisar_igc(save_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao analisar IGC: {e}")

    return JSONResponse({"arquivo": file.filename, "resumo": resumo})
