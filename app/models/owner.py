from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Owner(Base):
    __tablename__ = "owners"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    owner_info: Mapped[str] = mapped_column(String(255), nullable=False)
    office_address: Mapped[str] = mapped_column(String(255), nullable=False)
    owner_telephone: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)
    owner_email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    businesses = relationship(
        "Business",
        back_populates="owner",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
    )
