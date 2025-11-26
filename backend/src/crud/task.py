# backend/src/crud/task.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from backend.src.db.models.task import Task

async def get_active_tasks_count(db: AsyncSession, user_id: int) -> int:
    result = await db.execute(
        select(Task).filter(
            and_(Task.assignee_id == user_id, Task.status.in_(["todo", "inprogress"]))
        )
    )
    return len(result.scalars().all())