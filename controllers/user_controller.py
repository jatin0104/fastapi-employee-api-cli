from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.user import User


def get_all_users(db: Session) -> Sequence[User]:
    """Fetch all users from the 'users' table."""
    return db.scalars(select(User)).all()
