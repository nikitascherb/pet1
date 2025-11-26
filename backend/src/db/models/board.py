from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from ..base import Base

class Board(Base):
    __tablename__ = "boards"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), default="Main Board")

    columns: Mapped[List["Column"]] = relationship(
        back_populates="board", cascade="all, delete-orphan"
    )