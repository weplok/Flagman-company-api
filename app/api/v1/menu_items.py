from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.menu_item import MenuItemCRUD
from app.models.menu_item import MenuItem
from app.models.enterprise import Enterprise
from app.schemas.menu_item import MenuItemRead, MenuItemUpdate

router = APIRouter(prefix="/menu-items", tags=["menu-items"])


@router.get("", response_model=list[MenuItemRead])
def list_menu_items(db: Session = Depends(get_db)):
    return MenuItemCRUD.list(db)


@router.get("/{menu_item_id}", response_model=MenuItemRead)
def get_menu_item(menu_item_id: int, db: Session = Depends(get_db)):
    menu_item = MenuItemCRUD.get(db, menu_item_id)
    if menu_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return menu_item


@router.patch("/{menu_item_id}", response_model=MenuItemRead)
def update_menu_item(menu_item_id: int, payload: MenuItemUpdate, db: Session = Depends(get_db)):
    menu_item = MenuItemCRUD.get(db, menu_item_id)
    if menu_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")

    data = payload.model_dump(exclude_unset=True)
    if "enterprise_id" in data:
        enterprise = db.get(Enterprise, data["enterprise_id"])
        if enterprise is None:
            raise HTTPException(status_code=404, detail="Enterprise not found")
    return MenuItemCRUD.update(db, menu_item, payload)


@router.delete("/{menu_item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_menu_item(menu_item_id: int, db: Session = Depends(get_db)):
    menu_item = MenuItemCRUD.get(db, menu_item_id)
    if menu_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    MenuItemCRUD.delete(db, menu_item)
    return None
