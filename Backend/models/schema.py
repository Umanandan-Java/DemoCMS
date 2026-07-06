from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    TIMESTAMP,
    func
)

from sqlalchemy.dialects.postgresql import JSONB

from sqlalchemy.orm import relationship

from database import Base


class CmsPageSchema(Base):

    __tablename__ = "cms_page_schemas"

    id = Column(Integer, primary_key=True)

    page_id = Column(
        Integer,
        ForeignKey("cms_pages.id"),
        unique=True,
        nullable=False
    )

    schema = Column(
        JSONB,
        nullable=False
    )

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    updated_at = Column(
        TIMESTAMP,
        server_default=func.now(),
        onupdate=func.now()
    )

    page = relationship(
        "CmsPage",
        back_populates="schema"
    )