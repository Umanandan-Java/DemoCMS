from pydantic import BaseModel
from typing import Any, Dict, List, Optional


# --------------------------
# Pages List
# --------------------------

class PageResponse(BaseModel):
    id: int
    page_key: str
    display_name: str
    icon: Optional[str] = None


# --------------------------
# Editor Response
# --------------------------

class EditorResponse(BaseModel):
    page: Dict[str, Any]
    schema: Dict[str, Any]
    content: Dict[str, Any]


# --------------------------
# Save Draft
# --------------------------

class DraftUpdate(BaseModel):
    content: Dict[str, Any]


# --------------------------
# Publish
# --------------------------

class PublishRequest(BaseModel):
    note: Optional[str] = None