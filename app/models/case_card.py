import uuid
from sqlalchemy import String, Text, Integer, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.database import Base, UUIDMixin
from sqlalchemy.dialects.postgresql import UUID

class CaseCard(Base, UUIDMixin):
    __tablename__ = "case_card"

    image_url: Mapped[str] = mapped_column(String(500), nullable=True)
    project_type: Mapped[str] = mapped_column(String(50), nullable=True)
    logo_url: Mapped[str] = mapped_column(String(500), nullable=True)
    logo_alt: Mapped[str] = mapped_column(String(255), nullable=True)
    heading: Mapped[str] = mapped_column(String(255), nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    link_text: Mapped[str] = mapped_column(String(255), nullable=True)
    link_url: Mapped[str] = mapped_column(String(500), nullable=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    features: Mapped[list["CaseFeature"]] = relationship(
        "CaseFeature", back_populates="case", cascade="all, delete-orphan"
    )


class CaseFeature(Base, UUIDMixin):
    __tablename__ = "case_feature"

    case_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("case_card.id"))
    text: Mapped[str] = mapped_column(String(255), nullable=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    case: Mapped["CaseCard"] = relationship("CaseCard", back_populates="features")