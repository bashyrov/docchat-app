import datetime
from enum import StrEnum

from sqlalchemy import DateTime, func, String, ForeignKey, Text, Integer
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.database.db import Base


class DocumentStatusEnum(StrEnum):

    PENDING = "pending"
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True)
    filename: Mapped[str] = mapped_column(Text)
    storage_key: Mapped[str] = mapped_column(Text, nullable=True, unique=True)
    status: Mapped[DocumentStatusEnum] = mapped_column(default=DocumentStatusEnum.PENDING)
    pages: Mapped[int] = mapped_column(Integer, nullable=True)
    summary: Mapped[str] = mapped_column(String(length=255), nullable=True)
    error: Mapped[str] = mapped_column(nullable=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    user: Mapped["User"] = relationship(back_populates="documents")
