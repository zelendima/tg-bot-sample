import datetime
from typing import List

from sqlalchemy import DateTime, func, ForeignKey, Column, Integer, String, Float, JSON, PickleType
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    ...


class User(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(nullable=False)
    # balance: Mapped[float] = mapped_column(default=0, nullable=False)
    reg_date: Mapped[datetime.datetime] = mapped_column(nullable=False, server_default=func.now())
