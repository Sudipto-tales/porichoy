from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.api_key import APIKey
from app.core.security import generate_api_key, hash_api_key


def create(db: Session, user_id: int, label: str, scopes: str = "*"):
    raw_key = generate_api_key()
    key_record = APIKey(
        user_id=user_id,
        label=label,
        hashed_key=hash_api_key(raw_key),
        key_preview=raw_key[:12] + "...",  # e.g. "pk_aBcDeFgHiJ..."
        scopes=scopes,
    )
    db.add(key_record)
    db.commit()
    db.refresh(key_record)
    return key_record, raw_key   # raw_key returned ONCE, never stored


def list_for_user(db: Session, user_id: int) -> List[APIKey]:
    return (
        db.query(APIKey)
        .filter(APIKey.user_id == user_id, APIKey.is_active == True)
        .all()
    )


def revoke(db: Session, key_id: int, user_id: int) -> Optional[APIKey]:
    key = db.query(APIKey).filter(APIKey.id == key_id, APIKey.user_id == user_id).first()
    if key:
        key.is_active = False
        db.commit()
        db.refresh(key)
    return key


def touch(db: Session, key_id: int):
    """Update last_used_at timestamp."""
    db.query(APIKey).filter(APIKey.id == key_id).update(
        {"last_used_at": datetime.now(timezone.utc)}
    )
    db.commit()
