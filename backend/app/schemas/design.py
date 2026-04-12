from datetime import datetime
from typing import Any, Dict, Optional
from pydantic import BaseModel


class DesignCreate(BaseModel):
    title: str = "Untitled Design"
    category: str = "resume"
    template_id: Optional[int] = None
    canvas_data: Dict[str, Any] = {}
    user_data: Dict[str, Any] = {}


class DesignUpdate(BaseModel):
    title: Optional[str] = None
    canvas_data: Optional[Dict[str, Any]] = None
    user_data: Optional[Dict[str, Any]] = None
    status: Optional[str] = None


class DesignPublish(BaseModel):
    """Request to publish/unpublish a design with a custom slug."""
    public_slug: Optional[str] = None  # None = auto-generate


class DesignResponse(BaseModel):
    id: int
    user_id: int
    template_id: Optional[int]
    title: str
    category: str
    canvas_data: Dict[str, Any]
    user_data: Dict[str, Any]
    export_url: Optional[str]
    status: str
    public_slug: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DesignSummary(BaseModel):
    """Lightweight version for list endpoints."""
    id: int
    title: str
    category: str
    template_id: Optional[int]
    status: str
    public_slug: Optional[str]
    updated_at: datetime

    model_config = {"from_attributes": True}
