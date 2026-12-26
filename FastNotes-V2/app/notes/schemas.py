from pydantic import BaseModel

class Notebase(BaseModel):
    title:str
    content:str

class NoteCreate(Notebase):
    pass 

class NoteUpdate(Notebase):
    pass 

class NotePatch(BaseModel):
    title:str|None=None
    content:str|None=None

class NoteOut(Notebase):
    id:int

    class config:
        orm_mode=True

