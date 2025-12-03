from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/status", tags=["status"])

@router.get("/ping")
def ping():
    try:
        return {"ping": "pong", "service": "WAEcompetition backend"}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
