from __future__ import annotations

import uuid

from sqlalchemy import ForeignKey, JSON, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class GoalRecord(Base):
    __tablename__ = "goals"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    text: Mapped[str] = mapped_column(String(255), nullable=False)
    objective: Mapped[str] = mapped_column(String(255), nullable=False)
    workflow: Mapped["WorkflowRecord"] = relationship(
        back_populates="goal",
        cascade="all, delete-orphan",
        uselist=False,
    )


class WorkflowRecord(Base):
    __tablename__ = "workflows"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    goal_id: Mapped[str] = mapped_column(String, ForeignKey("goals.id"), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="planned")
    tasks: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    goal: Mapped[GoalRecord] = relationship(back_populates="workflow")
