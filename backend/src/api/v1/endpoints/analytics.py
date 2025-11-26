# backend/src/api/v1/endpoints/analytics.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ...db.session import get_db
from ...core.security import get_current_user
from ...services.risk_calculator import calculate_risk_level
from ...crud.task import get_active_tasks_count
from ...schemas.analytics import AnalyticsResponse

router = APIRouter(tags=["analytics"])

@router.get("/me", response_model=AnalyticsResponse)
async def my_analytics(
    current_user = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    load = await get_active_tasks_count(db, current_user.id)
    level, recs = await calculate_risk_level(current_user.id, db)
    return AnalyticsResponse(current_load=load, risk_level=level, recommendations=recs)