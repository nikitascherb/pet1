from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ...db.models.user import User
from ...schemas.user import UserCreate
from ...core.security import get_password_hash

async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).filter(User.email == email))
    return result.scalar_one_or_none()

async def create_user(db: AsyncSession, user_in: UserCreate):
    hashed = get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        hashed_password=hashed,
        full_name=user_in.full_name,
        role=user_in.role or "employee"
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user