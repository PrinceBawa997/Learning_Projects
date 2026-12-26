# FastNotes Learning Projects

A collection of progressive **FastAPI** + **SQLAlchemy (Async)** + **Alembic** learning projects by [PrinceBawa997](https://github.com/PrinceBawa997).

## Structure

```text
.
├── FastNotes-V1/
│   ├── app/
│   ├── alembic/
│   ├── alembic.ini
│   ├── requirements.txt
│   └── README.md
├── FastNotes-V2/
│   ├── app/
│   ├── alembic/
│   ├── alembic.ini
│   ├── requirements.txt
│   └── README.md
└── FastNotes-V3/
    ├── app/
    ├── alembic/
    ├── alembic.ini
    ├── requirements.txt
    └── README.md
```

## Versions Overview

- **[FastNotes-V1](./FastNotes-V1)**: Basic async CRUD API for notes using raw `dict` payloads.
- **[FastNotes-V2](./FastNotes-V2)**: Refactored notes CRUD API with Pydantic request/response schemas.
- **[FastNotes-V3](./FastNotes-V3)**: Multi-module API for managing students and classes with Pydantic v2 schemas.
