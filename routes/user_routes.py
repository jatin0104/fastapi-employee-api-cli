from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database_conn import get_db
from controllers.user_controller import get_all_users
from schemas.user import UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    """Fetch all users and return them as a JSON array."""
    return get_all_users(db)
