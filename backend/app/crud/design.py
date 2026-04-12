import secrets
from typing import List, Optional
from sqlalchemy.orm import Session
from slugify import slugify

from app.models.design import Design
from app.schemas.design import DesignCreate, DesignUpdate


def get_all_for_user(
    db: Session,
    user_id: int,
    category: Optional[str] = None,
    skip: int = 0,
    limit: int = 20,
) -> List[Design]:
    q = db.query(Design).filter(Design.user_id == user_id, Design.is_active == True)
    if category:
        q = q.filter(Design.category == category)
    return q.order_by(Design.updated_at.desc()).offset(skip).limit(limit).all()


def get_by_id(db: Session, design_id: int, user_id: int) -> Optional[Design]:
    return db.query(Design).filter(
        Design.id == design_id,
        Design.user_id == user_id,
        Design.is_active == True,
    ).first()


def get_by_public_slug(db: Session, slug: str) -> Optional[Design]:
    return db.query(Design).filter(
        Design.public_slug == slug,
        Design.status == "published",
        Design.is_active == True,
    ).first()


def create(db: Session, user_id: int, data: DesignCreate) -> Design:
    design = Design(
        user_id=user_id,
        template_id=data.template_id,
        title=data.title,
        category=data.category,
        canvas_data=data.canvas_data,
        user_data=data.user_data,
    )
    db.add(design)
    db.commit()
    db.refresh(design)
    return design


def update(db: Session, design: Design, data: DesignUpdate) -> Design:
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(design, field, value)
    db.commit()
    db.refresh(design)
    return design


def publish(db: Session, design: Design, public_slug: Optional[str] = None) -> Design:
    if not public_slug:
        # Auto-generate a unique slug
        base = slugify(design.title)
        public_slug = f"{base}-{secrets.token_hex(4)}"
    # Check uniqueness
    existing = db.query(Design).filter(
        Design.public_slug == public_slug
    ).first()
    if existing and existing.id != design.id:
        public_slug = f"{public_slug}-{secrets.token_hex(3)}"
    design.public_slug = public_slug
    design.status = "published"
    db.commit()
    db.refresh(design)
    return design


def unpublish(db: Session, design: Design) -> Design:
    design.status = "draft"
    design.public_slug = None
    db.commit()
    db.refresh(design)
    return design


def set_export_url(db: Session, design: Design, url: str) -> Design:
    design.export_url = url
    db.commit()
    db.refresh(design)
    return design


def soft_delete(db: Session, design: Design) -> Design:
    design.is_active = False
    db.commit()
    db.refresh(design)
    return design
