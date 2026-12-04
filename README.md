# User Management API (FastAPI + PostgreSQL)

A FastAPI REST API structured with the **MVC (Model–View–Controller)** pattern using **SQLAlchemy 2.0** and **PostgreSQL**.

## Project Structure

```text
.
├── config/
│   ├── __init__.py
│   └── database_conn.py     # PostgreSQL engine, SessionLocal, Base, and get_db()
├── models/
│   ├── __init__.py
│   └── user.py              # SQLAlchemy ORM model for the 'users' table
├── schemas/
│   ├── __init__.py
│   └── user.py              # Pydantic response schema (JSON view)
├── controllers/
│   ├── __init__.py
│   └── user_controller.py   # Database query/business logic
├── routes/
│   ├── __init__.py
│   └── user_routes.py       # FastAPI route handlers
├── main.py                  # FastAPI app initialization and table creation lifespan
├── .env.example             # Sample environment variables template
└── .gitignore
```

## Tech Stack

- **Python** 3.12+
- **FastAPI** & **Uvicorn**
- **SQLAlchemy** 2.x
- **PostgreSQL** (`psycopg2-binary`)
- **Pydantic** v2

## Setup & Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo-folder>
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and update it with your local PostgreSQL credentials:

```bash
cp .env.example .env
```

```env
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
```

> **Note:** `.env` is listed in `.gitignore` so your database credentials are never committed to GitHub. Ensure the target database already exists in PostgreSQL.

## Running the Server

```bash
uvicorn main:app --reload
```

On startup, FastAPI automatically creates the `users` table if it does not already exist.

- **API Base URL:** `http://127.0.0.1:8000`
- **Interactive Swagger Docs:** `http://127.0.0.1:8000/docs`

### Test Database Connection Standalone

```bash
python -m config.database_conn
```

## API Endpoints

### `GET /users/`

Fetches all users from the `users` table and returns them as JSON (excluding `password` from the response).

**Example Response (`200 OK`):**

```json
[
  {
    "id": 1,
    "name": "Alice",
    "email": "alice@example.com",
    "contact": "9876543210",
    "is_active": true,
    "created_at": "2026-12-02T11:30:00Z",
    "updated_at": "2026-12-02T11:30:00Z"
  }
]
```

## Database Table (`users`)

| Column       | Type                     | Constraints                    |
| ------------ | ------------------------ | ------------------------------ |
| `id`         | `Integer`                | Primary key, indexed           |
| `name`       | `String(100)`            | Not null                       |
| `password`   | `String(255)`            | Not null (hidden in responses) |
| `email`      | `String(255)`            | Unique, indexed, not null      |
| `contact`    | `String(20)`             | Nullable                       |
| `is_active`  | `Boolean`                | Default `True`, not null       |
| `created_at` | `DateTime(timezone=True)`| Server default `now()`         |
| `updated_at` | `DateTime(timezone=True)`| Server default & auto-update   |
