from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from ..base import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    role: Mapped[str] = mapped_column(String(20), default="employee")

    tasks: Mapped[List["Task"]] = relationship(back_populates="assignee", cascade="all, delete-orphan")
    surveys: Mapped[List["Survey"]] = relationship(back_populates="user", cascade="all, delete-orphan")