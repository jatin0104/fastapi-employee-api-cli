"""PostgreSQL database configuration and session management."""

import os
from pathlib import Path

from sqlalchemy import URL, create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker


def _load_env_file() -> None:
    """Load key=value pairs from the project's .env file into os.environ."""
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.is_file():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("'\""))


def _require_env(name: str) -> str:
    """Return a required environment variable or raise a clear setup error."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing environment variable '{name}'. "
            "Copy .env.example to .env and fill in your database credentials."
        )
    return value


_load_env_file()

# 1. PostgreSQL connection settings loaded from environment / .env
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=_require_env("DB_USER"),
    password=_require_env("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=_require_env("DB_NAME"),
)

# 2. Create the SQLAlchemy engine (manages the actual connection pool to PostgreSQL)
engine = create_engine(DATABASE_URL)

# 3. Create a Session factory (each Session handles a single database conversation/transaction)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


# 4. Base class that all your database table models will inherit from
class Base(DeclarativeBase):
    pass


# 5. Helper function to open a session, let your code use it, and always close it afterward
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 6. Quick test to check if the PostgreSQL connection works
if __name__ == "__main__":
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("PostgreSQL connected! Test query result:", result.scalar())
