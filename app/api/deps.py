from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import SessionLocal
from fastapi import Depends

async def get_db():
    async with SessionLocal() as session:
        yield session

DBSession = Annotated[AsyncSession, Depends(get_db)]
