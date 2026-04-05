from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.security import hash_password
from app.models.business import Business
from app.models.enterprise import Enterprise
from app.models.menu_item import MenuItem
from app.models.owner import Owner
from app.schemas.owner import OwnerCreate, OwnerUpdate


class OwnerCRUD:
    @staticmethod
    def create(db: Session, data: OwnerCreate) -> Owner:
        payload = data.model_dump()
        password = payload.pop("password")
        owner = Owner(
            **payload,
            password_hash=hash_password(password),
        )
        db.add(owner)
        db.commit()
        db.refresh(owner)
        return owner

    @staticmethod
    def list(db: Session) -> list[Owner]:
        return db.execute(select(Owner).order_by(Owner.id)).scalars().all()

    @staticmethod
    def get(db: Session, owner_id: int) -> Owner | None:
        return db.get(Owner, owner_id)

    @staticmethod
    def get_by_email(db: Session, owner_email: str) -> Owner | None:
        stmt = select(Owner).where(Owner.owner_email == owner_email)
        return db.execute(stmt).scalar_one_or_none()

    @staticmethod
    def get_full(db: Session, owner_id: int) -> Owner | None:
        stmt = (
            select(Owner)
            .where(Owner.id == owner_id)
            .options(
                selectinload(Owner.businesses)
                .selectinload(Business.enterprises)
                .selectinload(Enterprise.menu_items)
            )
        )
        return db.execute(stmt).scalar_one_or_none()

    @staticmethod
    def update(db: Session, owner: Owner, data: OwnerUpdate) -> Owner:
        payload = data.model_dump(exclude_unset=True)
        for key, value in payload.items():
            setattr(owner, key, value)
        db.commit()
        db.refresh(owner)
        return owner

    @staticmethod
    def delete(db: Session, owner: Owner) -> None:
        db.delete(owner)
        db.commit()
