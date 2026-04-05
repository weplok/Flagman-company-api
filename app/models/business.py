from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Business(Base):
    __tablename__ = "businesses"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("owners.id", ondelete="CASCADE"), index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    inn: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)
    ogrn: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)

    owner = relationship("Owner", back_populates="businesses", lazy="selectin")
    enterprises = relationship(
        "Enterprise",
        back_populates="business",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
    )
