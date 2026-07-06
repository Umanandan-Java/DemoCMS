from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    TIMESTAMP,
    func
)

from sqlalchemy.orm import relationship

from database import Base


class CmsPage(Base):
    __tablename__ = "cms_pages"

    id = Column(Integer, primary_key=True, index=True)

    page_key = Column(String(100), unique=True, nullable=False)

    display_name = Column(String(255), nullable=False)

    icon = Column(String(100))

    sort_order = Column(Integer, default=0)

    is_active = Column(Boolean, default=True)

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    updated_at = Column(
        TIMESTAMP,
        server_default=func.now(),
        onupdate=func.now()
    )

    schema = relationship(
        "CmsPageSchema",
        back_populates="page",
        uselist=False,
        cascade="all, delete"
    )

    draft = relationship(
        "CmsDraft",
        back_populates="page",
        uselist=False,
        cascade="all, delete"
    )

    versions = relationship(
        "CmsVersion",
        back_populates="page",
        cascade="all, delete"
    )