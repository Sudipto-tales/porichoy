from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class TemplateCreate(BaseModel):
    name: str
    category: str = "resume"
    description: Optional[str] = None
    canvas_data: Dict[str, Any] = {}
    is_public: bool = True
    is_premium: bool = False
    tags: Optional[str] = None


class TemplateUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    canvas_data: Optional[Dict[str, Any]] = None
    is_public: Optional[bool] = None
    is_premium: Optional[bool] = None
    tags: Optional[str] = None


class TemplateResponse(BaseModel):
    id: int
    name: str
    slug: str
    category: str
    description: Optional[str]
    canvas_data: Dict[str, Any]
    thumbnail_url: Optional[str]
    is_public: bool
    is_premium: bool
    tags: Optional[str]
    use_count: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class TemplateSummary(BaseModel):
    """Lightweight version for lists — excludes heavy canvas_data."""
    id: int
    name: str
    slug: str
    category: str
    description: Optional[str]
    thumbnail_url: Optional[str]
    is_premium: bool
    tags: Optional[str]
    use_count: int

    model_config = {"from_attributes": True}
