from fastapi import FastAPI
from app.routes import router as api_router

app = FastAPI(title="students-insights-api",
              description="Micro API de ejemplo generada con asistencia de Replit Ghostwriter",
              version="0.1.0")

app.include_router(api_router, prefix="/api")

@app.get("/")
async def root():
    return {"status": "ok", "message": "students-insights-api running"}
