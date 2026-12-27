import os 
from collections.abc import AsyncIterator
from datetime import datetime

from dotenv import load_dotenv
from sqlalchemy import DateTime, func
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABSE URL IS NOT SE.USE A URL SUCH AS"
        "postgresql+asyncpg://user:password@localhost:5432/fasttodo."
    )
if not DATABASE_URL.startswith('postgresql+asyncpg://'):
    raise ValueError("DATABSE_URL should be postgresql+asyncpg driver")

engine = create_async_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    __abstract__ = True

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        nullable=False, 
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )


async def get_db() -> AsyncIterator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session


async def close_db() -> None:
    await engine.dispose() 
    