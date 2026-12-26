from pydantic import BaseModel

class Studentbase(BaseModel):
    name:str
    student_class:int

class StudentCreate(Studentbase):
    pass 

class StudentUpdate(Studentbase):
    pass 

class PartiallyStudentUpdate(BaseModel):
    name:str|None=None
    student_class:int|None=None

class StudentName(BaseModel):
    name:str

class StudentOut(Studentbase):
    id:int