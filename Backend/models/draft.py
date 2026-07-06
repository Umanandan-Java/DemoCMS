from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    TIMESTAMP,
    func
)

from sqlalchemy.orm import relationship

from sqlalchemy.dialects.postgresql import JSONB

from database import Base


class CmsDraft(Base):

    __tablename__ = "cms_drafts"

    id = Column(Integer, primary_key=True)

    page_id = Column(
        Integer,
        ForeignKey("cms_pages.id"),
        unique=True,
        nullable=False
    )

    content = Column(
        JSONB,
        nullable=False
    )

    updated_at = Column(
        TIMESTAMP,
        server_default=func.now(),
        onupdate=func.now()
    )

    page = relationship(
        "CmsPage",
        back_populates="draft"
    )