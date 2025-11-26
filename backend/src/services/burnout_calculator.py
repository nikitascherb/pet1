# backend/src/services/risk_calculator.py
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from ..crud.task import get_active_tasks_count
from ..db.models.survey import Survey
from sqlalchemy import select, desc

async def calculate_risk_level(user_id: int, db: AsyncSession) -> tuple[str, list[str]]:
    # 1. Загрузка задачами
    load = await get_active_tasks_count(db, user_id)
    load_score = min(load / 7.0, 1.0)  # 7+ задач = максимум

    # 2. Последний опрос (за последние 14 дней)
    result = await db.execute(
        select(Survey).filter(Survey.user_id == user_id)
        .order_by(desc(Survey.created_at)).limit(1)
    )
    survey = result.scalar_one_or_none()
    survey_score = survey.risk_index if survey else 0.5

    total_risk = load_score * 0.6 + survey_score * 0.4

    if total_risk < 0.35:
        return "low", ["Всё отлично!"]
    elif total_risk < 0.65:
        return "medium", ["Снизьте нагрузку", "Возьмите паузу"]
    else:
        return "high", ["Срочно отдохните!", "Обратитесь к руководителю"]