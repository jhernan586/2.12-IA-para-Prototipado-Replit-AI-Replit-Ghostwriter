from pydantic import BaseModel, Field
from typing import Optional

class StudentData(BaseModel):
    gender: str = Field(..., example="female")
    parental_level_of_education: str = Field(..., example="bachelor's degree")
    lunch: str = Field(..., example="standard")
    test_preparation_course: str = Field(..., example="none")
    math_score: Optional[float] = Field(None, example=72.0)
    reading_score: Optional[float] = Field(None, example=72.0)
    writing_score: Optional[float] = Field(None, example=74.0)

class PredictionResponse(BaseModel):
    predicted_score: float
    recommendation: str
