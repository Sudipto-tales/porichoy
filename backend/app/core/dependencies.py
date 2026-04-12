from typing import Optional
from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer, APIKeyHeader

from sqlalchemy.orm import Session

from app.core.security import decode_token, verify_api_key
from app.db.database import get_db
from app.models.user import User
from app.models.api_key import APIKey

# ─── Scheme definitions ──────────────────────────────────────────────────────
bearer_scheme = HTTPBearer(auto_error=False)
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


# ─── JWT auth ────────────────────────────────────────────────────────────────
def _get_user_from_token(token: str, db: Session) -> Optional[User]:
    payload = decode_token(token)
    if not payload or payload.get("type") != "access":
        return None
    user_id: str = payload.get("sub")
    if not user_id:
        return None
    return db.query(User).filter(User.id == int(user_id), User.is_active == True).first()


# ─── API Key auth ─────────────────────────────────────────────────────────────
def _get_user_from_api_key(raw_key: str, db: Session) -> Optional[User]:
    # Fetch all active keys (indexed by prefix for efficiency in prod)
    keys = db.query(APIKey).filter(APIKey.is_active == True).all()
    for key_record in keys:
        if verify_api_key(raw_key, key_record.hashed_key):
            user = db.query(User).filter(
                User.id == key_record.user_id, User.is_active == True
            ).first()
            return user
    return None


# ─── Unified dependency: JWT OR API Key ──────────────────────────────────────
def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Security(bearer_scheme),
    api_key: Optional[str] = Security(api_key_header),
    db: Session = Depends(get_db),
) -> User:
    user: Optional[User] = None

    if credentials:
        user = _get_user_from_token(credentials.credentials, db)

    if user is None and api_key:
        user = _get_user_from_api_key(api_key, db)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing credentials. Use Bearer JWT token or X-API-Key header.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


# ─── Admin-only guard ─────────────────────────────────────────────────────────
def get_admin_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required.",
        )
    return current_user
