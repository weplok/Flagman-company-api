from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.business import BusinessCRUD
from app.crud.enterprise import EnterpriseCRUD
from app.models.business import Business
from app.models.enterprise import Enterprise
from app.models.owner import Owner
from app.schemas.business import BusinessRead, BusinessUpdate, BusinessWithEnterprisesRead
from app.schemas.enterprise import EnterpriseCreate, EnterpriseRead

router = APIRouter(prefix="/businesses", tags=["businesses"])


@router.get("", response_model=list[BusinessRead])
def list_businesses(db: Session = Depends(get_db)):
    return BusinessCRUD.list(db)


@router.get("/{business_id}", response_model=BusinessRead)
def get_business(business_id: int, db: Session = Depends(get_db)):
    business = BusinessCRUD.get(db, business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")
    return business


@router.get("/{business_id}/full", response_model=BusinessWithEnterprisesRead)
def get_business_full(business_id: int, db: Session = Depends(get_db)):
    business = BusinessCRUD.get_full(db, business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")
    return business


@router.patch("/{business_id}", response_model=BusinessRead)
def update_business(business_id: int, payload: BusinessUpdate, db: Session = Depends(get_db)):
    business = BusinessCRUD.get(db, business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")

    data = payload.model_dump(exclude_unset=True)

    if "owner_id" in data:
        owner = db.get(Owner, data["owner_id"])
        if owner is None:
            raise HTTPException(status_code=404, detail="Owner not found")
    if "inn" in data:
        existing = db.query(Business).filter(Business.inn == data["inn"], Business.id != business_id).first()
        if existing:
            raise HTTPException(status_code=409, detail="Business INN already exists")
    if "ogrn" in data:
        existing = db.query(Business).filter(Business.ogrn == data["ogrn"], Business.id != business_id).first()
        if existing:
            raise HTTPException(status_code=409, detail="Business OGRN already exists")

    return BusinessCRUD.update(db, business, payload)


@router.delete("/{business_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_business(business_id: int, db: Session = Depends(get_db)):
    business = BusinessCRUD.get(db, business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")
    BusinessCRUD.delete(db, business)
    return None


@router.post("/{business_id}/enterprises", response_model=EnterpriseRead, status_code=status.HTTP_201_CREATED)
def create_enterprise_for_business(business_id: int, payload: EnterpriseCreate, db: Session = Depends(get_db)):
    if payload.business_id != business_id:
        raise HTTPException(status_code=400, detail="business_id in path and body must match")

    business = BusinessCRUD.get(db, business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")

    return EnterpriseCRUD.create(db, payload)


@router.get("/{business_id}/enterprises", response_model=list[EnterpriseRead])
def list_business_enterprises(business_id: int, db: Session = Depends(get_db)):
    business = BusinessCRUD.get(db, business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")
    return EnterpriseCRUD.list_by_business(db, business_id)
