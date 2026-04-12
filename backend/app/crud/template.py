from typing import List, Optional
from sqlalchemy.orm import Session
from slugify import slugify

from app.models.template import Template
from app.schemas.template import TemplateCreate, TemplateUpdate


def _unique_slug(db: Session, name: str) -> str:
    base = slugify(name)
    slug = base
    counter = 1
    while db.query(Template).filter(Template.slug == slug).first():
        slug = f"{base}-{counter}"
        counter += 1
    return slug


def get_all(
    db: Session,
    category: Optional[str] = None,
    is_public: bool = True,
    skip: int = 0,
    limit: int = 20,
) -> List[Template]:
    q = db.query(Template).filter(Template.is_active == True)
    if is_public:
        q = q.filter(Template.is_public == True)
    if category:
        q = q.filter(Template.category == category)
    return q.order_by(Template.use_count.desc()).offset(skip).limit(limit).all()


def get_by_id(db: Session, template_id: int) -> Optional[Template]:
    return db.query(Template).filter(
        Template.id == template_id, Template.is_active == True
    ).first()


def get_by_slug(db: Session, slug: str) -> Optional[Template]:
    return db.query(Template).filter(
        Template.slug == slug, Template.is_active == True
    ).first()


def create(db: Session, data: TemplateCreate, created_by: int) -> Template:
    slug = _unique_slug(db, data.name)
    tmpl = Template(
        created_by=created_by,
        name=data.name,
        slug=slug,
        category=data.category,
        description=data.description,
        canvas_data=data.canvas_data,
        is_public=data.is_public,
        is_premium=data.is_premium,
        tags=data.tags,
    )
    db.add(tmpl)
    db.commit()
    db.refresh(tmpl)
    return tmpl


def update(db: Session, tmpl: Template, data: TemplateUpdate) -> Template:
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(tmpl, field, value)
    db.commit()
    db.refresh(tmpl)
    return tmpl


def set_thumbnail(db: Session, tmpl: Template, path: str) -> Template:
    tmpl.thumbnail_url = path
    db.commit()
    db.refresh(tmpl)
    return tmpl


def increment_use(db: Session, template_id: int):
    db.query(Template).filter(Template.id == template_id).update(
        {"use_count": Template.use_count + 1}
    )
    db.commit()


def soft_delete(db: Session, tmpl: Template) -> Template:
    tmpl.is_active = False
    db.commit()
    db.refresh(tmpl)
    return tmpl
