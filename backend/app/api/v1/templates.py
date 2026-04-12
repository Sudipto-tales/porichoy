import os
import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.dependencies import get_current_user, get_admin_user
from app.core.config import settings
from app.models.user import User
from app.schemas.template import TemplateCreate, TemplateResponse, TemplateSummary, TemplateUpdate
import app.crud.template as crud_template

router = APIRouter(prefix="/templates", tags=["Templates"])

ALLOWED_IMAGE_TYPES = {"image/png", "image/jpeg", "image/webp"}


def _save_file(file: UploadFile, subfolder: str = "thumbnails") -> str:
    upload_dir = os.path.join(settings.UPLOAD_DIR, subfolder)
    os.makedirs(upload_dir, exist_ok=True)
    ext = os.path.splitext(file.filename or "file.png")[1]
    filename = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(upload_dir, filename)
    with open(path, "wb") as f:
        f.write(file.file.read())
    return f"/{subfolder}/{filename}"


# ─── Public endpoints ─────────────────────────────────────────────────────────

@router.get("", response_model=List[TemplateSummary])
def list_templates(
    category: Optional[str] = Query(None, description="Filter by category: resume | portfolio"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    List all public templates. No authentication required.
    Ordered by popularity (use_count).
    """
    return crud_template.get_all(db, category=category, is_public=True, skip=skip, limit=limit)


@router.get("/{template_id}", response_model=TemplateResponse)
def get_template(template_id: int, db: Session = Depends(get_db)):
    """
    Retrieve the full template including canvas_data JSON.
    Use this to render a preview or fork the template for a new design.
    """
    tmpl = crud_template.get_by_id(db, template_id)
    if not tmpl or not tmpl.is_public:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Template not found.")
    return tmpl


@router.get("/slug/{slug}", response_model=TemplateResponse)
def get_template_by_slug(slug: str, db: Session = Depends(get_db)):
    """Retrieve template by human-readable slug."""
    tmpl = crud_template.get_by_slug(db, slug)
    if not tmpl or not tmpl.is_public:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Template not found.")
    return tmpl


# ─── Authenticated / Admin endpoints ─────────────────────────────────────────

@router.post("", response_model=TemplateResponse, status_code=status.HTTP_201_CREATED)
def create_template(
    data: TemplateCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),  # Admin only for MVP
):
    """
    Create a new template. Admin access required.
    Provide the full Konva.js stage JSON in `canvas_data`.
    """
    return crud_template.create(db, data, created_by=current_user.id)


@router.post("/{template_id}/thumbnail", response_model=TemplateResponse)
def upload_thumbnail(
    template_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """
    Upload a thumbnail image for a template (PNG/JPEG/WebP, max 10MB).
    """
    if file.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(status_code=400, detail="Only PNG, JPEG, or WebP images are allowed.")
    tmpl = crud_template.get_by_id(db, template_id)
    if not tmpl:
        raise HTTPException(status_code=404, detail="Template not found.")
    path = _save_file(file, subfolder="thumbnails")
    return crud_template.set_thumbnail(db, tmpl, path)


@router.patch("/{template_id}", response_model=TemplateResponse)
def update_template(
    template_id: int,
    data: TemplateUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Update template metadata or canvas_data. Admin only."""
    tmpl = crud_template.get_by_id(db, template_id)
    if not tmpl:
        raise HTTPException(status_code=404, detail="Template not found.")
    return crud_template.update(db, tmpl, data)


@router.delete("/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Soft-delete a template. Admin only."""
    tmpl = crud_template.get_by_id(db, template_id)
    if not tmpl:
        raise HTTPException(status_code=404, detail="Template not found.")
    crud_template.soft_delete(db, tmpl)
