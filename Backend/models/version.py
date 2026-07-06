from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    TIMESTAMP,
    Text,
    func
)

from sqlalchemy.orm import relationship

from sqlalchemy.dialects.postgresql import JSONB

from database import Base


class CmsVersion(Base):

    __tablename__ = "cms_versions"

    id = Column(Integer, primary_key=True)

    page_id = Column(
        Integer,
        ForeignKey("cms_pages.id"),
        nullable=False
    )

    version_number = Column(
        Integer,
        nullable=False
    )

    content = Column(
        JSONB,
        nullable=False
    )

    published_by = Column(
        Integer
    )

    note = Column(
        Text
    )

    published_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    page = relationship(
        "CmsPage",
        back_populates="versions"
    )