from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.api_key import APIKeyCreate, APIKeyResponse, APIKeyCreatedResponse
import app.crud.api_key as crud_key

router = APIRouter(prefix="/api-keys", tags=["API Keys"])


@router.post("", response_model=APIKeyCreatedResponse, status_code=status.HTTP_201_CREATED)
def create_api_key(
    data: APIKeyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Generate a new API key for programmatic access.

    ⚠️  The full key is returned **only once** in `raw_key`.
    Store it securely — it cannot be retrieved again.

    Use the key as: `X-API-Key: pk_xxxxx` in all API requests.
    Optionally restrict access with `scopes` (e.g. `"templates:read designs:write"`).
    """
    key_record, raw_key = crud_key.create(
        db,
        user_id=current_user.id,
        label=data.label,
        scopes=data.scopes,
    )
    return APIKeyCreatedResponse(
        id=key_record.id,
        label=key_record.label,
        key_preview=key_record.key_preview,
        scopes=key_record.scopes,
        is_active=key_record.is_active,
        last_used_at=key_record.last_used_at,
        created_at=key_record.created_at,
        raw_key=raw_key,
    )


@router.get("", response_model=List[APIKeyResponse])
def list_api_keys(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all active API keys for the authenticated user."""
    return crud_key.list_for_user(db, current_user.id)


@router.delete("/{key_id}", status_code=status.HTTP_204_NO_CONTENT)
def revoke_api_key(
    key_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Revoke (deactivate) an API key. It will immediately stop working.
    """
    key = crud_key.revoke(db, key_id, current_user.id)
    if not key:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="API key not found or does not belong to you.",
        )
