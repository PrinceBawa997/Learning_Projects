from app.notes import services as model_services
from fastapi import FastAPI

app=FastAPI()


@app.post("/notes")
async def create_notes(new_note:dict):
    note= await model_services.create_note(new_note["title"],new_note["content"])
    return note

@app.get("/all_notes")
async def get_all_notes():
    note= await model_services.get_note()
    return note

@app.get("/get_notes_with_id/{note_id}")
async def get_note(note_id:int):
    note= await model_services.get_note_by_id(note_id)
    return note

@app.put("/update_note/{note_id}")
async def update_note(note_id:int,new_note:dict):
    new_title=new_note.get("title")
    new_content=new_note.get("content")
    note= await model_services.update_notes(note_id,new_title,new_content)
    return note

@app.patch("/update_title/{note_id}")
async def update_note_title(note_id:int,new_note:dict):
    new_title=new_note.get("title")
    new_content=new_note.get("content")
    note= await model_services.partial_update_notes(note_id,new_title,new_content)
    return note

@app.delete("/delete_notes/{note_id}")
async def delete_notes(note_id:int):
    note=await model_services.delete_notes(note_id)
    return note