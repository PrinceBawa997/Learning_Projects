from app.db.base import Base
from sqlalchemy import Integer,String
from sqlalchemy.orm import mapped_column,Mapped

class Class_tables(Base):
    __tablename__="class"

    class_id:Mapped[int]=mapped_column(primary_key=True,autoincrement=True)

    class_name:Mapped[int]=mapped_column(Integer)
    
    class_teacher:Mapped[str]=mapped_column(String(10))

    def __repr__(self) -> str:
        return f"Class_tables(class_id={self.class_id},class_name={self.class_name},class_teacher={self.class_teacher})"
    