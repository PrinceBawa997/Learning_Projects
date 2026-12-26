from fastapi import FastAPI
from app.notes import services as model_services
from app.notes.schemas import NoteCreate,NoteOut,NotePatch,NoteUpdate

app=FastAPI()



@app.post("/note",response_model=NoteOut)
async def note_create(new_note:NoteCreate):
    note=await model_services.create_note(new_note)
    return note

@app.get("/note",response_model=list[NoteOut])
async def get_notes():
    note=await model_services.get_all_notes()
    return note

@app.get("/note_by_id/{note_id}",response_model=NoteOut)
async def get_note_using_id(note_id:int):
    note =await model_services.get_note_with_id(note_id)
    return note

@app.put("/note_update/{note_id}",response_model=NoteOut)
async def update_notes(note_id:int,new_note:NoteUpdate):
    note= await model_services.update_note(note_id,new_note)
    return note

@app.patch("/partial_update/{note_id}",response_model=NoteOut)
async def patially_update(note_id:int,new_note:NotePatch):
    note= await model_services.partially_update_note(note_id,new_note)
    return note

@app.delete("/delete_note/{note_id}")
async def delete_notes(note_id:int):
    note=await model_services.delete_note(note_id)
    return note