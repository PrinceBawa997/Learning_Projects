from pydantic import BaseModel,ConfigDict

class Classbase(BaseModel):
    class_name:int
    class_teacher:str

class ClassCreate(Classbase):
    pass 

class ClassUpdate(Classbase):
    pass 

class ClassUpdatePartially(BaseModel):
    class_name:int|None=None
    class_teacher:str|None=None

class ClassNote(Classbase):
     model_config = ConfigDict(from_attributes=True)
     class_id:int

