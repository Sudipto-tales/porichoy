from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from app.db.database import Base


class APIKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    # Human-readable label set by the developer
    label = Column(String(100), nullable=False)

    # Only the HASH is stored — raw key is shown once at creation
    hashed_key = Column(Text, nullable=False)

    # Prefix (first 8 chars of raw key) stored for display/listing without exposing the full key
    key_preview = Column(String(20), nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)

    # Optional scopes for fine-grained access (e.g. "templates:read designs:write")
    scopes = Column(String(500), default="*", nullable=False)

    last_used_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    def __repr__(self):
        return f"<APIKey id={self.id} label={self.label} preview={self.key_preview}>"
