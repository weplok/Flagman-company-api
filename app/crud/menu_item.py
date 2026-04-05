from sqlalchemy import select
from sqlalchemy.orm import Session
from typing import List

from app.models.menu_item import MenuItem
from app.schemas.menu_item import MenuItemCreate, MenuItemUpdate


class MenuItemCRUD:
    @staticmethod
    def create(db: Session, data: MenuItemCreate) -> MenuItem:
        menu_item = MenuItem(**data.model_dump())
        db.add(menu_item)
        db.commit()
        db.refresh(menu_item)
        return menu_item

    @staticmethod
    def list(db: Session) -> list[MenuItem]:
        return db.execute(select(MenuItem).order_by(MenuItem.id)).scalars().all()

    @staticmethod
    def list_by_enterprise(db: Session, enterprise_id: int) -> List[MenuItem]:
        stmt = select(MenuItem).where(MenuItem.enterprise_id == enterprise_id).order_by(MenuItem.id)
        return db.execute(stmt).scalars().all()

    @staticmethod
    def get(db: Session, menu_item_id: int) -> MenuItem | None:
        return db.get(MenuItem, menu_item_id)

    @staticmethod
    def update(db: Session, menu_item: MenuItem, data: MenuItemUpdate) -> MenuItem:
        payload = data.model_dump(exclude_unset=True)
        for key, value in payload.items():
            setattr(menu_item, key, value)
        db.commit()
        db.refresh(menu_item)
        return menu_item

    @staticmethod
    def delete(db: Session, menu_item: MenuItem) -> None:
        db.delete(menu_item)
        db.commit()
