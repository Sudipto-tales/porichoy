from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class APIKeyCreate(BaseModel):
    label: str
    scopes: str = "*"  # e.g. "templates:read designs:write"


class APIKeyResponse(BaseModel):
    id: int
    label: str
    key_preview: str
    scopes: str
    is_active: bool
    last_used_at: Optional[datetime]
    created_at: datetime

    model_config = {"from_attributes": True}


class APIKeyCreatedResponse(APIKeyResponse):
    """Returned ONLY once at creation — contains the raw key."""
    raw_key: str
