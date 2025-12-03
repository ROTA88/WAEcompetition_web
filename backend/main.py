from fastapi import FastAPI
from backend.routers.igc_router import router as igc_router
from backend.routers.ranking_router import router as ranking_router
from backend.routers.status_router import router as status_router
import os

app = FastAPI(title="WAEcompetition API (backend)")

# garante pasta uploads dentro da pasta backend
BASE_DIR = os.path.dirname(__file__)
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOADS_DIR, exist_ok=True)

# registra routers
app.include_router(status_router)
app.include_router(igc_router)
app.include_router(ranking_router)

@app.get("/")
def root():
    return {"status": "ok", "message": "WAEcompetition backend online"}
