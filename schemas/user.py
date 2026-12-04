from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserResponse(BaseModel):
    """JSON response schema (view) for a User record."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    contact: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
