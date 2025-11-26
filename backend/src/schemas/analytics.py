# backend/src/schemas/analytics.py
from pydantic import BaseModel
from typing import List

class AnalyticsResponse(BaseModel):
    current_load: int
    risk_level: str  # low | medium | high
    recommendations: List[str]