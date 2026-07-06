from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from database import get_db

from services.cms_service import (
    get_all_pages,
    get_editor,
    save_draft
)
from schemas.cms import DraftUpdate


router = APIRouter(
    prefix="/cms",
    tags=["CMS"]
)

@router.get("/pages")
def pages(
    db: Session = Depends(get_db)
):

    return get_all_pages(db)

@router.get("/pages/{page_key}/editor")
def editor(
    page_key: str,
    db: Session = Depends(get_db)
):

    return get_editor(
        page_key,
        db
    )


@router.put("/pages/{page_key}/draft")
def update_draft(
    page_key: str,
    draft: DraftUpdate,
    db: Session = Depends(get_db)
):

    return save_draft(
        page_key=page_key,
        content=draft.content,
        db=db
    )