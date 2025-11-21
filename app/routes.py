from fastapi import APIRouter
from app.models import StudentData, PredictionResponse
from app.utils import simple_predict

router = APIRouter()

@router.get("/health")
async def health():
    return {"status": "healthy"}

@router.post("/predict", response_model=PredictionResponse)
async def predict(data: StudentData):
    score = simple_predict(data)
    return PredictionResponse(predicted_score=score, recommendation="Intervención recomendada si score < 60")
