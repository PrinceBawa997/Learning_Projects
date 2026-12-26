from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession
import os
from typing import Annotated
from fastapi import Depends

dir_path=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
path=os.path.join(dir_path,"sqlite.db")

db_url=f"sqlite+aiosqlite:///{path}"

engine=create_async_engine(db_url,echo=True)

async_session=async_sessionmaker(engine,expire_on_commit=True)

async def get_db():
    async with async_session() as session:
        yield session

sessiondep=Annotated[AsyncSession,Depends(get_db)]