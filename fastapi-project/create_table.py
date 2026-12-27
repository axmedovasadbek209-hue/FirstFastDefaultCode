import asyncio
from db.connection import Base
from db.connection import engine
from api.models.user import User,Profile,Book


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await engine.dispose()
    print(f"Jadvallar yaratildi yoki mavjud: {', '.join(sorted(Base.metadata.tables))}")


asyncio.run(create_tables())