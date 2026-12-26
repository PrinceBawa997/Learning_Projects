from app.db.base import Base
from sqlalchemy import Integer,String,Text
from sqlalchemy.orm import mapped_column,Mapped

class Student(Base):
    __tablename__="student"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(20))
    student_class:Mapped[int]=mapped_column(Integer,nullable=False)

    def __repr__(self)->str:
        return f"Student(id={self.id},name={self.name},student_class={self.student_class})"
    