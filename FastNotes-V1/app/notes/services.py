from app.notes.models import Notes
from app.db.config import async_session
from sqlalchemy import select
from fastapi import HTTPException


async def create_note(title:str,content:str):
    async with async_session() as session:
        note=Notes(title=title,content=content)
        session.add(note)
        await session.commit()
        await session.refresh(note)
        return note

async def get_note():
    async with async_session() as session:
        stmt=select(Notes)
        note=await session.scalars(stmt)
        return note.all()

async def get_note_by_id(note_id:int):
    async with async_session() as session:
        note=await session.get(Notes,note_id)
        
        if note is None:
            raise HTTPException(status_code=404,detail="Note is not available")

        return note

async def update_notes(note_id:int,new_content:str,new_title:str):
    async with async_session() as session:
        note= await session.get(Notes,note_id)
        if note is None:
            raise HTTPException(status_code=404,detail="Note is not available")
        note.title=new_title
        note.content=new_content
        await session.commit()
        await session.refresh(note)
        return note


async def partial_update_notes(note_id:int,new_title:str|None=None,new_content:str|None=None):
    async with async_session() as session:
        note= await session.get(Notes,note_id)
        if note is None:
            raise HTTPException(status_code=404,detail="note is not available")
        if new_title is not None:
            note.title=new_title
        if new_content is not None:
            note.content=new_content
        await session.commit()
        await session.refresh(note)
        return note



async def delete_notes(note_id:id):
    async with async_session() as session:
        note= await session.get(Notes,note_id)
        if note is None:
            raise HTTPException(status_code=404,details="note is not available")
        await session.delete(note)
        await session.commit()
        return{"message":f"note which have id={note_id} is delete"}