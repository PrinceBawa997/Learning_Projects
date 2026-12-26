from app.db.config import async_session
from app.student.schemas import PartiallyStudentUpdate,Studentbase,StudentCreate,StudentOut,StudentUpdate,StudentName
from sqlalchemy import select
from app.student.models import Student
from fastapi import HTTPException
from app.db.config import sessiondep
from sqlalchemy.ext.asyncio import AsyncSession

async def create_new_student(session:AsyncSession,new_student:StudentCreate)->StudentOut:
        student=  Student(name=new_student.name,student_class=new_student.student_class)
        session.add(student)
        await session.commit()
        await session.refresh(student)
        return student

async def get_all_student(session:AsyncSession):
        stmt=select(Student)
        student= await session.scalars(stmt)
        if student is None:
            raise HTTPException(status_code=404,detail="students not available")
        return student.all()

async def get_student_with_id(session:AsyncSession,student_id:int)->StudentOut:
        student=await session.get(Student,student_id)
        if student is None:
            raise HTTPException(status_code=404,detail="students not available")
        await session.commit()
        await session.refresh(student)
        return student

async def get_student_with_name(session:AsyncSession,student_name:StudentName):
    async with async_session() as session:
        stmt=select(Student).where(Student.name==student_name.name)
        result = await session.execute(stmt)
        students= result.scalars().all()
        return students

async def update_student(session:AsyncSession,student_id:int,new_student:StudentUpdate)->StudentOut:
    async with async_session() as session:
        student= await session.get(Student,student_id)
        if student is None:
            raise HTTPException(status_code=404,detail="students not available")
        student.name=new_student.name
        student.student_class=new_student.student_class
        await session.commit()
        await session.refresh(student)
        return student

async def partially_update(session:AsyncSession,student_id:int,new_student:PartiallyStudentUpdate)->StudentOut:
    async with async_session() as session:
        student= await session.get(Student,student_id)
        if student is None:
            raise HTTPException(status_code=404,detail="students not available")
        if new_student.name is not None:
            student.name=new_student.name
        if new_student.student_class is not None:
            student.student_class=new_student.student_class
        await session.commit()
        await session.refresh(student)
        return student 

async def delet_student(session:AsyncSession,student_id:int):
    async with async_session() as session:
        student= await session.get(Student,student_id)
        if student is None:
            raise HTTPException(status_code=404,detail="students not available")
        await session.delete(student)
        await session.commit()
        return{"message":f"student with id={student_id} is deleted"}
    
