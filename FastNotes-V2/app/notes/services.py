from app.notes.models import Note
from app.db.config import async_session
from sqlalchemy import select
from fastapi import HTTPException
from app.notes.schemas import NoteCreate,NoteOut,NotePatch,NoteUpdate
from typing import List


async def create_note(new_note:NoteCreate)->NoteOut:
    async with async_session() as session:
        note=Note(title=new_note.title,content=new_note.content)
        session.add(note)
        await session.commit()
        await session.refresh(note)
        return note

async def get_all_notes()->List[NoteOut]:
    async with async_session() as session:
        stmt=select(Note)
        note=await session.scalars(stmt)
        if not note:
            raise HTTPException(status_code=404,detail="notes is not available")
        return note.all()

async def get_note_with_id(note_id:int)->NoteOut:
    async with async_session() as session:
        note=await session.get(Note,note_id)
        if note is None:
            raise HTTPException(status_code=404,detail="notes is not available")
        await session.commit()
        await session.refresh(note)
        return note

async def update_note(note_id:int,new_note:NoteUpdate)->NoteOut:
    async with async_session() as session:
        note= await session.get(Note,note_id)
        if note is None:
            raise HTTPException(status_code=404,detail="notes is not available")
        note.title=new_note.title
        note.content=new_note.content
        await session.commit()
        await session.refresh(note)
        return note

async def partially_update_note(note_id:int,new_note:NotePatch)->NoteOut:
    async with async_session() as session:
        note=await session.get(Note,note_id)
        if note is None:
            raise HTTPException(status_code=404,detail="notes is not available")

        if new_note.title is not None:
            note.title=new_note.title
        if new_note.content is not None:
            note.content=new_note.content
        await session.commit()
        await session.refresh(note)
        return note

async def delete_note(note_id:int):
    async with async_session() as session:
        note=await session.get(Note,note_id)
        if note is None:
            raise HTTPException(status_code=404,detail="notes is not available")
        await session.delete(note)
        await session.commit()
        return{"message":f"note from id={note_id} id deleted"}
    

