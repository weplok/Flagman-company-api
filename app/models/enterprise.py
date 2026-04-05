from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Enterprise(Base):
    __tablename__ = "enterprises"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    business_id: Mapped[int] = mapped_column(ForeignKey("businesses.id", ondelete="CASCADE"), index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    coordinates: Mapped[str | None] = mapped_column(String(128), nullable=True)
    work_hours_start: Mapped[str] = mapped_column(String(32), nullable=False)
    work_hours_end: Mapped[str] = mapped_column(String(32), nullable=False)
    category: Mapped[str] = mapped_column(String(128), nullable=False)
    contacts: Mapped[str | None] = mapped_column(String(255), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    business = relationship("Business", back_populates="enterprises", lazy="selectin")
    menu_items = relationship(
        "MenuItem",
        back_populates="enterprise",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
    )
