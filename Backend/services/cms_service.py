from sqlalchemy.orm import Session
from models import CmsPage
from fastapi import HTTPException
from models import (
    CmsPage,
    CmsPageSchema,
    CmsDraft
)


def get_all_pages(db: Session):

    pages = (
        db.query(CmsPage)
        .filter(CmsPage.is_active == True)
        .order_by(CmsPage.sort_order)
        .all()
    )

    return pages





def get_editor(page_key: str, db: Session):

    page = (
        db.query(CmsPage)
        .filter(CmsPage.page_key == page_key)
        .first()
    )

    if not page:
        raise HTTPException(
            status_code=404,
            detail="Page not found"
        )

    schema = (
        db.query(CmsPageSchema)
        .filter(CmsPageSchema.page_id == page.id)
        .first()
    )

    draft = (
        db.query(CmsDraft)
        .filter(CmsDraft.page_id == page.id)
        .first()
    )

    return {

        "page": {

            "id": page.id,

            "page_key": page.page_key,

            "display_name": page.display_name

        },

        "schema": schema.schema if schema else {},

        "content": draft.content if draft else {}

    }



def save_draft(
    page_key: str,
    content: dict,
    db: Session
):

    page = (
        db.query(CmsPage)
        .filter(CmsPage.page_key == page_key)
        .first()
    )

    if not page:
        raise HTTPException(
            status_code=404,
            detail="Page not found"
        )

    draft = (
        db.query(CmsDraft)
        .filter(CmsDraft.page_id == page.id)
        .first()
    )

    if draft:

        draft.content = content

    else:

        draft = CmsDraft(
            page_id=page.id,
            content=content
        )

        db.add(draft)

    db.commit()

    db.refresh(draft)

    return {

        "message": "Draft saved successfully",

        "page_key": page.page_key

    }