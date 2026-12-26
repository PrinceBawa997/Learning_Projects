from app.student_class.models import Class_tables
from app.db.config import async_session
from app.student_class.schemas import ClassCreate,ClassNote,ClassUpdate,ClassUpdatePartially
from fastapi import HTTPException
from sqlalchemy import select
from app.db.config import sessiondep
from sqlalchemy.ext.asyncio import AsyncSession

async def createclass(session:AsyncSession,new_class:ClassCreate):
        classes=Class_tables(class_name=new_class.class_name,class_teacher=new_class.class_teacher)
        session.add(classes)
        await session.commit()
        await session.refresh(classes)
        return classes

async def get_classes_data(session:AsyncSession):
        stmt=select(Class_tables)
        result=await session.scalars(stmt)
        classes=result.all()
        if not classes :
            raise HTTPException(status_code=404,detail="classes is not available")
        return classes

async def update_classes(session:AsyncSession,class_id:int,new_class:ClassUpdatePartially):
    async with async_session() as session:
        classes= await session.get(Class_tables,class_id)
        if not classes :
            raise HTTPException(status_code=404,detail="classes is not available")
        if new_class.class_name is not None:
            classes.class_name=new_class.class_name
        if new_class.class_teacher is not None:
            classes.class_teacher=new_class.class_teacher

        await session.commit()
        await session.refresh(classes)
        return classes
