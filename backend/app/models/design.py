from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, JSON
from app.db.database import Base


class Design(Base):
    __tablename__ = "designs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    # Optionally linked to a template it was forked from
    template_id = Column(Integer, ForeignKey("templates.id", ondelete="SET NULL"), nullable=True, index=True)

    title = Column(String(255), nullable=False, default="Untitled Design")

    # resume | portfolio
    category = Column(String(50), nullable=False, default="resume")

    # The merged user-customized canvas data (Konva JSON)
    canvas_data = Column(JSON, nullable=False, default=dict)

    # Flattened user data fields (name, email, etc.) for quick API access
    user_data = Column(JSON, nullable=False, default=dict)

    # Exported PDF or image path
    export_url = Column(String(500), nullable=True)

    # draft | published
    status = Column(String(50), default="draft", nullable=False)

    # Public link slug (if user publishes their portfolio/resume)
    public_slug = Column(String(255), unique=True, nullable=True, index=True)

    # Soft-delete
    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    def __repr__(self):
        return f"<Design id={self.id} title={self.title} user_id={self.user_id}>"
