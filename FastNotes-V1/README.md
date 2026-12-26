# FastNotes V1

A basic async CRUD API built with **FastAPI**, **SQLAlchemy (Async)**, **SQLite (`aiosqlite`)**, and **Alembic** migrations.

## Project Structure

```text
FastNotes-V1/
├── app/
│   ├── db/
│   │   ├── base.py
│   │   └── config.py
│   ├── notes/
│   │   ├── models.py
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
| `POST` | `/notes` | Create a new note (`title`, `content`) |
| `GET` | `/all_notes` | Retrieve all notes |
| `GET` | `/get_notes_with_id/{note_id}` | Retrieve a note by ID |
| `PUT` | `/update_note/{note_id}` | Update a note |
| `PATCH` | `/update_title/{note_id}` | Partially update a note |
| `DELETE` | `/delete_notes/{note_id}` | Delete a note |
