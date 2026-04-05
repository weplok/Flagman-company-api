from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.enterprise import EnterpriseCRUD
from app.crud.menu_item import MenuItemCRUD
from app.models.enterprise import Enterprise
from app.models.business import Business
from app.schemas.enterprise import EnterpriseRead, EnterpriseUpdate, EnterpriseWithMenuItemsRead
from app.schemas.menu_item import MenuItemCreate, MenuItemRead

router = APIRouter(prefix="/enterprises", tags=["enterprises"])


@router.get("", response_model=list[EnterpriseRead])
def list_enterprises(db: Session = Depends(get_db)):
    return EnterpriseCRUD.list(db)


@router.get("/{enterprise_id}", response_model=EnterpriseRead)
def get_enterprise(enterprise_id: int, db: Session = Depends(get_db)):
    enterprise = EnterpriseCRUD.get(db, enterprise_id)
    if enterprise is None:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return enterprise


@router.get("/{enterprise_id}/full", response_model=EnterpriseWithMenuItemsRead)
def get_enterprise_full(enterprise_id: int, db: Session = Depends(get_db)):
    enterprise = EnterpriseCRUD.get_full(db, enterprise_id)
    if enterprise is None:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return enterprise


@router.patch("/{enterprise_id}", response_model=EnterpriseRead)
def update_enterprise(enterprise_id: int, payload: EnterpriseUpdate, db: Session = Depends(get_db)):
    enterprise = EnterpriseCRUD.get(db, enterprise_id)
    if enterprise is None:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    data = payload.model_dump(exclude_unset=True)

    if "business_id" in data:
        business = db.get(Business, data["business_id"])
        if business is None:
            raise HTTPException(status_code=404, detail="Business not found")
    return EnterpriseCRUD.update(db, enterprise, payload)


@router.delete("/{enterprise_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_enterprise(enterprise_id: int, db: Session = Depends(get_db)):
    enterprise = EnterpriseCRUD.get(db, enterprise_id)
    if enterprise is None:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    EnterpriseCRUD.delete(db, enterprise)
    return None


@router.post("/{enterprise_id}/menu-items", response_model=MenuItemRead, status_code=status.HTTP_201_CREATED)
def create_menu_item_for_enterprise(enterprise_id: int, payload: MenuItemCreate, db: Session = Depends(get_db)):
    if payload.enterprise_id != enterprise_id:
        raise HTTPException(status_code=400, detail="enterprise_id in path and body must match")

    enterprise = EnterpriseCRUD.get(db, enterprise_id)
    if enterprise is None:
        raise HTTPException(status_code=404, detail="Enterprise not found")

    return MenuItemCRUD.create(db, payload)


@router.get("/{enterprise_id}/menu-items", response_model=list[MenuItemRead])
def list_enterprise_menu_items(enterprise_id: int, db: Session = Depends(get_db)):
    enterprise = EnterpriseCRUD.get(db, enterprise_id)
    if enterprise is None:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return MenuItemCRUD.list_by_enterprise(db, enterprise_id)
