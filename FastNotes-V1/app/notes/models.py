from app.db.base import Base
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import mapped_column, Mapped

class Notes(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    content: Mapped[str] = mapped_column(Text)

    def __repr__(self)->str:
        return f"Notes(id={self.id},title={self.title},content={self.content})"

    