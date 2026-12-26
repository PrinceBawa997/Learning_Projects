# FastNotes V2

An improved version of FastNotes introducing **Pydantic schemas** (`NoteCreate`, `NoteUpdate`, `NotePatch`, `NoteOut`) for request validation and response serialization, built with **FastAPI**, **SQLAlchemy (Async)**, **SQLite (`aiosqlite`)**, and **Alembic**.

## Project Structure

```text
FastNotes-V2/
├── app/
│   ├── db/
│   │   ├── base.py
│   │   └── config.py
│   ├── notes/
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── services.py
│   └── main.py
├── alembic/
├── alembic.ini
├── requirements.txt
└── README.md
```

## Setup & Run

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Interactive API docs: `http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/note` | Create a new note |
| `GET` | `/note` | Retrieve all notes |
| `GET` | `/note_by_id/{note_id}` | Retrieve a note by ID |
| `PUT` | `/note_update/{note_id}` | Update a note |
| `PATCH` | `/partial_update/{note_id}` | Partially update a note |
| `DELETE` | `/delete_note/{note_id}` | Delete a note |
