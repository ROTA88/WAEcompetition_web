from fastapi import APIRouter, UploadFile
from backend.igc.igc_reader import parse_igc

router = APIRouter(prefix="/igc", tags=["IGC"])

@router.post("/upload")
async def upload_igc(file: UploadFile):
    path = f"/tmp/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())
    fixes = parse_igc(path)
    return {"points": len(fixes), "data": fixes[:5]}
