from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from typing import List

from app.models.business import Business
from app.models.enterprise import Enterprise
from app.models.menu_item import MenuItem
from app.models.owner import Owner
from app.schemas.business import BusinessCreate, BusinessUpdate


class BusinessCRUD:
    @staticmethod
    def create(db: Session, data: BusinessCreate) -> Business:
        business = Business(**data.model_dump())
        db.add(business)
        db.commit()
        db.refresh(business)
        return business

    @staticmethod
    def list(db: Session) -> list[Business]:
        return db.execute(select(Business).order_by(Business.id)).scalars().all()

    @staticmethod
    def list_by_owner(db: Session, owner_id: int) -> List[Business]:
        return db.query(Business).filter(Business.owner_id == owner_id).all()

    @staticmethod
    def get(db: Session, business_id: int) -> Business | None:
        return db.get(Business, business_id)

    @staticmethod
    def get_full(db: Session, business_id: int) -> Business | None:
        stmt = (
            select(Business)
            .where(Business.id == business_id)
            .options(
                selectinload(Business.enterprises)
                .selectinload(Enterprise.menu_items)
            )
        )
        return db.execute(stmt).scalar_one_or_none()

    @staticmethod
    def update(db: Session, business: Business, data: BusinessUpdate) -> Business:
        payload = data.model_dump(exclude_unset=True)
        for key, value in payload.items():
            setattr(business, key, value)
        db.commit()
        db.refresh(business)
        return business

    @staticmethod
    def delete(db: Session, business: Business) -> None:
        db.delete(business)
        db.commit()
