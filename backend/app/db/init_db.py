import logging
from sqlalchemy.orm import Session

from app.db.database import engine, Base
from app.models import user, api_key, template, design  # noqa: F401 — registers all models
from app.core.config import settings
from app.core.security import hash_password

logger = logging.getLogger(__name__)


def init_db(db: Session) -> None:
    """Create all tables and seed admin user if not present."""
    Base.metadata.create_all(bind=engine)
    logger.info("✅ Database tables created.")

    # Seed admin
    from app.models.user import User
    admin = db.query(User).filter(User.email == settings.ADMIN_EMAIL).first()
    if not admin:
        admin = User(
            email=settings.ADMIN_EMAIL,
            full_name="Admin",
            hashed_password=hash_password(settings.ADMIN_PASSWORD),
            is_admin=True,
            plan="enterprise",
        )
        db.add(admin)
        db.commit()
        logger.info(f"✅ Admin user seeded: {settings.ADMIN_EMAIL}")
    else:
        logger.info("ℹ️  Admin user already exists, skipping seed.")
