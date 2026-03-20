from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base, UUIDMixin

class SocialNetwork(Base, UUIDMixin):
    __tablename__ = "social_network"

    platform: Mapped[str] = mapped_column(String(50), nullable=True)
    label: Mapped[str] = mapped_column(String(100), nullable=True)
    url: Mapped[str] = mapped_column(String(500), nullable=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)