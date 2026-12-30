import datetime
from sqlalchemy import ForeignKey, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.security import generate_uuid_token, count_token_expiration
from app.database.db import Base


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(primary_key=True)
    expires_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True))
    jti: Mapped[str] = mapped_column(String(36), unique=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    user: Mapped["User"] = relationship(back_populates="refresh_tokens")

class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"

    id: Mapped[int] = mapped_column(primary_key=True)
    token: Mapped[str] = mapped_column(unique=True, default=generate_uuid_token)
    expires_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), default=count_token_expiration)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    user: Mapped["User"] = relationship(back_populates="password_reset_tokens")
