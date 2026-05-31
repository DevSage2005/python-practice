from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import  AsyncSession
from database import async_session_maker
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session