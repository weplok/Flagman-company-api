from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_password
from app.crud.business import BusinessCRUD
from app.crud.owner import OwnerCRUD
from app.models.owner import Owner
from app.schemas.business import BusinessCreate, BusinessRead, BusinessWithEnterprisesRead
from app.schemas.owner import (
    OwnerAuthCheckResponse,
    OwnerCreate,
    OwnerLogin,
    OwnerRead,
    OwnerUpdate,
    OwnerWithBusinessesRead,
)

router = APIRouter(prefix="/owners", tags=["owners"])


@router.post("", response_model=OwnerRead, status_code=status.HTTP_201_CREATED)
def create_owner(payload: OwnerCreate, db: Session = Depends(get_db)):
    existing_email = db.query(Owner).filter(Owner.owner_email == payload.owner_email).first()
    if existing_email:
        raise HTTPException(status_code=409, detail="Owner email already exists")
    existing_phone = db.query(Owner).filter(Owner.owner_telephone == payload.owner_telephone).first()
    if existing_phone:
        raise HTTPException(status_code=409, detail="Owner telephone already exists")
    return OwnerCRUD.create(db, payload)


@router.post("/check-credentials", response_model=OwnerAuthCheckResponse)
def check_owner_credentials(payload: OwnerLogin, db: Session = Depends(get_db)):
    owner = OwnerCRUD.get_by_email(db, payload.owner_email)
    if owner is None:
        return {"valid": False}

    if not verify_password(payload.password, owner.password_hash):
        return {"valid": False}

    return {"valid": True}

@router.get("", response_model=list[OwnerRead])
def list_owners(db: Session = Depends(get_db)):
    return OwnerCRUD.list(db)


@router.get("/{owner_id}", response_model=OwnerRead)
def get_owner(owner_id: int, db: Session = Depends(get_db)):
    owner = OwnerCRUD.get(db, owner_id)
    if owner is None:
        raise HTTPException(status_code=404, detail="Owner not found")
    return owner


@router.get("/{owner_id}/full", response_model=OwnerWithBusinessesRead)
def get_owner_full(owner_id: int, db: Session = Depends(get_db)):
    owner = OwnerCRUD.get_full(db, owner_id)
    if owner is None:
        raise HTTPException(status_code=404, detail="Owner not found")
    return owner


@router.patch("/{owner_id}", response_model=OwnerRead)
def update_owner(owner_id: int, payload: OwnerUpdate, db: Session = Depends(get_db)):
    owner = OwnerCRUD.get(db, owner_id)
    if owner is None:
        raise HTTPException(status_code=404, detail="Owner not found")

    data = payload.model_dump(exclude_unset=True)
    if "owner_email" in data:
        existing = db.query(Owner).filter(Owner.owner_email == data["owner_email"], Owner.id != owner_id).first()
        if existing:
            raise HTTPException(status_code=409, detail="Owner email already exists")
    if "owner_telephone" in data:
        existing = db.query(Owner).filter(Owner.owner_telephone == data["owner_telephone"], Owner.id != owner_id).first()
        if existing:
            raise HTTPException(status_code=409, detail="Owner telephone already exists")

    return OwnerCRUD.update(db, owner, payload)


@router.delete("/{owner_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_owner(owner_id: int, db: Session = Depends(get_db)):
    owner = OwnerCRUD.get(db, owner_id)
    if owner is None:
        raise HTTPException(status_code=404, detail="Owner not found")
    OwnerCRUD.delete(db, owner)
    return None


@router.post("/{owner_id}/businesses", response_model=BusinessRead, status_code=status.HTTP_201_CREATED)
def create_business_for_owner(owner_id: int, payload: BusinessCreate, db: Session = Depends(get_db)):
    if payload.owner_id != owner_id:
        raise HTTPException(status_code=400, detail="owner_id in path and body must match")

    owner = OwnerCRUD.get(db, owner_id)
    if owner is None:
        raise HTTPException(status_code=404, detail="Owner not found")

    from app.models.business import Business
    if db.query(Business).filter(Business.inn == payload.inn).first():
        raise HTTPException(status_code=409, detail="Business INN already exists")
    if db.query(Business).filter(Business.ogrn == payload.ogrn).first():
        raise HTTPException(status_code=409, detail="Business OGRN already exists")

    return BusinessCRUD.create(db, payload)


@router.get("/{owner_id}/businesses", response_model=list[BusinessRead])
def list_owner_businesses(owner_id: int, db: Session = Depends(get_db)):
    owner = OwnerCRUD.get(db, owner_id)
    if owner is None:
        raise HTTPException(status_code=404, detail="Owner not found")
    return BusinessCRUD.list_by_owner(db, owner_id)
