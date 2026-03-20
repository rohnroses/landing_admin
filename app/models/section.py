from sqlalchemy import String, Text, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base, UUIDMixin, CreatedUpdatedMixin, SoftDeleteMixin


class Section(Base, UUIDMixin):
    __tablename__ = "sections"

    key: Mapped[str] = mapped_column(String(255), unique=True)
    tag: Mapped[str] = mapped_column(String(255), nullable=True)
    heading: Mapped[str] = mapped_column(String(500), nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)

