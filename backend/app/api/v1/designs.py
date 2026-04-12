from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.design import DesignCreate, DesignPublish, DesignResponse, DesignSummary, DesignUpdate
import app.crud.design as crud_design
import app.crud.template as crud_template

router = APIRouter(prefix="/designs", tags=["Designs"])


@router.get("", response_model=List[DesignSummary])
def list_designs(
    category: Optional[str] = Query(None, description="Filter by: resume | portfolio"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    List all designs owned by the authenticated user.
    Works with both JWT (`Authorization: Bearer`) and API Key (`X-API-Key`).
    """
    return crud_design.get_all_for_user(db, current_user.id, category=category, skip=skip, limit=limit)


@router.post("", response_model=DesignResponse, status_code=status.HTTP_201_CREATED)
def create_design(
    data: DesignCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new design.
    - If `template_id` is provided, the template's `canvas_data` can be used as the base.
    - Provide your customized `user_data` (name, email, etc.) and optional overridden `canvas_data`.
    """
    if data.template_id:
        tmpl = crud_template.get_by_id(db, data.template_id)
        if not tmpl:
            raise HTTPException(status_code=404, detail="Template not found.")
        # Merge template canvas if user did not provide their own
        if not data.canvas_data:
            data.canvas_data = tmpl.canvas_data
        crud_template.increment_use(db, data.template_id)
    return crud_design.create(db, current_user.id, data)


@router.get("/{design_id}", response_model=DesignResponse)
def get_design(
    design_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Retrieve a specific design (must belong to you)."""
    design = crud_design.get_by_id(db, design_id, current_user.id)
    if not design:
        raise HTTPException(status_code=404, detail="Design not found.")
    return design


@router.patch("/{design_id}", response_model=DesignResponse)
def update_design(
    design_id: int,
    data: DesignUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Update a design's title, canvas_data, user_data, or status.
    Only updates the fields you provide.
    """
    design = crud_design.get_by_id(db, design_id, current_user.id)
    if not design:
        raise HTTPException(status_code=404, detail="Design not found.")
    return crud_design.update(db, design, data)


@router.post("/{design_id}/publish", response_model=DesignResponse)
def publish_design(
    design_id: int,
    data: DesignPublish,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Publish a design to generate a public URL.
    Optionally provide a `public_slug` (auto-generated if omitted).
    Published designs are accessible at: `/public/{slug}`
    """
    design = crud_design.get_by_id(db, design_id, current_user.id)
    if not design:
        raise HTTPException(status_code=404, detail="Design not found.")
    return crud_design.publish(db, design, data.public_slug)


@router.post("/{design_id}/unpublish", response_model=DesignResponse)
def unpublish_design(
    design_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Remove a design from public access."""
    design = crud_design.get_by_id(db, design_id, current_user.id)
    if not design:
        raise HTTPException(status_code=404, detail="Design not found.")
    return crud_design.unpublish(db, design)


@router.delete("/{design_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_design(
    design_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Soft-delete a design (irrecoverable via API)."""
    design = crud_design.get_by_id(db, design_id, current_user.id)
    if not design:
        raise HTTPException(status_code=404, detail="Design not found.")
    crud_design.soft_delete(db, design)


# ─── Public route — no auth needed ───────────────────────────────────────────
@router.get("/public/{slug}", response_model=DesignResponse)
def get_public_design(slug: str, db: Session = Depends(get_db)):
    """
    Retrieve a published design by its public slug.
    No authentication required — usable for public portfolio/resume pages.
    """
    design = crud_design.get_by_public_slug(db, slug)
    if not design:
        raise HTTPException(status_code=404, detail="Published design not found.")
    return design
