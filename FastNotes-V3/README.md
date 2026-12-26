# FastNotes V3

A multi-module **FastAPI** learning project managing both **Students** and **Classes**, using **SQLAlchemy (Async)**, **SQLite (`aiosqlite`)**, **Pydantic v2** schemas, and **Alembic** migrations.

## Project Structure

```text
FastNotes-V3/
├── app/
│   ├── db/
│   │   ├── base.py
│   │   └── config.py
│   ├── student/
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── services.py
│   ├── student_class/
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

### Students

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/student` | Create a student |
| `GET` | `/student` | Retrieve all students |
| `GET` | `/student/{student_id}` | Retrieve a student by ID |
| `GET` | `/student_with_name?name=...` | Search students by name |
| `PUT` | `/student/{student_id}` | Update a student |
| `PATCH` | `/student/{student_id}` | Partially update a student |
| `DELETE` | `/student/{student_id}` | Delete a student |

### Classes

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/create_class` | Create a class |
| `GET` | `/get_classes` | Retrieve all classes |
| `PATCH` | `/partially_update_class/{class_id}` | Partially update a class |
