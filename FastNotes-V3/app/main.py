from fastapi import FastAPI
from app.student.schemas import PartiallyStudentUpdate,Studentbase,StudentCreate,StudentOut,StudentUpdate,StudentName
from app.student_class.schemas import ClassCreate,ClassNote,ClassUpdate,ClassUpdatePartially
from app.student import services as model_services
from app.student_class import services as class_services
from typing import List
from app.db.config import sessiondep


app=FastAPI()

@app.post("/student",response_model=StudentOut)
async def create_new_students(session:sessiondep,new_student:StudentCreate):
    student=await model_services.create_new_student(session,new_student)
    return student

@app.get("/student")
async def get_students(session:sessiondep):
    student=await model_services.get_all_student(session)
    return student 

@app.get("/student/{student_id}")
async def get_students(session:sessiondep,student_id:int):
    student= await model_services.get_student_with_id(session,student_id)
    return student 

@app.get("/student_with_name",response_model=List[StudentOut])
async def student_name(session:sessiondep,name:str):
    student=await model_services.get_student_with_name(session,StudentName(name=name))
    return student

@app.put("/student/{student_id}",response_model=StudentOut)
async def update_students(session:sessiondep,student_id:int,new_student:StudentUpdate):
    student=await model_services.update_student(session,student_id,new_student)
    return student

@app.patch("/student/{student_id}",response_model=StudentOut)
async def partially_update_student(session:sessiondep,student_id:int,new_student:PartiallyStudentUpdate):
    student=await model_services.partially_update(session,student_id,new_student)
    return student

@app.delete("/student/{student_id}")
async def delete_Students(session:sessiondep,student_id:int):
    student=await model_services.delet_student(session,student_id)
    return student


@app.post("/create_class")
async def create_classes(session:sessiondep,new_class:ClassCreate):
    classes=await class_services.createclass(session,new_class)
    return classes

@app.get("/get_classes", response_model=List[ClassNote])
async def get_all_classes(session:sessiondep):
    classes = await class_services.get_classes_data(session)
    return classes

@app.patch("/partially_update_class/{class_id}")
async def patial_update_classes(session:sessiondep,class_id:int,new_class:ClassUpdatePartially):
    classes=await class_services.update_classes(session,class_id,new_class)
    return classes