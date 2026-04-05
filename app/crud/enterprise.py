from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from typing import List

from app.models.enterprise import Enterprise
from app.models.menu_item import MenuItem
from app.schemas.enterprise import EnterpriseCreate, EnterpriseUpdate


class EnterpriseCRUD:
    @staticmethod
    def create(db: Session, data: EnterpriseCreate) -> Enterprise:
        enterprise = Enterprise(**data.model_dump())
        db.add(enterprise)
        db.commit()
        db.refresh(enterprise)
        return enterprise

    @staticmethod
    def list(db: Session) -> list[Enterprise]:
        stmt = select(Enterprise).order_by(Enterprise.id)
        return db.execute(stmt).scalars().all()

    @staticmethod
    def list_by_business(db: Session, business_id: int) -> List[Enterprise]:
        stmt = select(Enterprise).where(Enterprise.business_id == business_id).order_by(Enterprise.id)
        return db.execute(stmt).scalars().all()

    @staticmethod
    def get(db: Session, enterprise_id: int) -> Enterprise | None:
        return db.get(Enterprise, enterprise_id)

    @staticmethod
    def get_full(db: Session, enterprise_id: int) -> Enterprise | None:
        stmt = (
            select(Enterprise)
            .where(Enterprise.id == enterprise_id)
            .options(selectinload(Enterprise.menu_items))
        )
        return db.execute(stmt).scalar_one_or_none()

    @staticmethod
    def update(db: Session, enterprise: Enterprise, data: EnterpriseUpdate) -> Enterprise:
        payload = data.model_dump(exclude_unset=True)
        for key, value in payload.items():
            setattr(enterprise, key, value)
        db.commit()
        db.refresh(enterprise)
        return enterprise

    @staticmethod
    def delete(db: Session, enterprise: Enterprise) -> None:
        db.delete(enterprise)
        db.commit()
