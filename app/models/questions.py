import datetime

from sqlalchemy import DateTime, func, ForeignKey, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.database.db import Base


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    question: Mapped[str] = mapped_column(Text)
    answer: Mapped[str] = mapped_column(Text)
    tokens: Mapped[int] = mapped_column(default=0)
    sources: Mapped[list[dict]] = mapped_column(JSON, default=[])
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id", ondelete="SET NULL"), nullable=True)
