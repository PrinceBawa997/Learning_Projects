from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import os

dir_path=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
path=os.path.join(dir_path,"sqlite.db")

db_url = f"sqlite+aiosqlite:///{path}"

engine = create_async_engine(db_url, echo=True)
async_session=async_sessionmaker(engine, expire_on_commit=False)