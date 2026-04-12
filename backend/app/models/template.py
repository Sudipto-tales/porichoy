from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, JSON
from app.db.database import Base


class Template(Base):
    __tablename__ = "templates"

    id = Column(Integer, primary_key=True, index=True)

    # Ownership — null means it's a system/global template
    created_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)

    name = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, index=True, nullable=False)

    # resume | portfolio
    category = Column(String(50), nullable=False, default="resume")

    description = Column(Text, nullable=True)

    # The full Konva.js canvas/stage JSON for rendering
    canvas_data = Column(JSON, nullable=False, default=dict)

    # Thumbnail image path (relative to UPLOAD_DIR)
    thumbnail_url = Column(String(500), nullable=True)

    is_public = Column(Boolean, default=True, nullable=False)
    is_premium = Column(Boolean, default=False, nullable=False)

    # Soft-delete
    is_active = Column(Boolean, default=True, nullable=False)

    tags = Column(String(500), nullable=True)  # comma-separated
    use_count = Column(Integer, default=0, nullable=False)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    def __repr__(self):
        return f"<Template id={self.id} slug={self.slug} category={self.category}>"
