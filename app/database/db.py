from sqlalchemy.orm import DeclarativeBase
from app.database.engine import async_session_maker


class Base(DeclarativeBase):
    pass


async def get_db():
    async with async_session_maker() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
