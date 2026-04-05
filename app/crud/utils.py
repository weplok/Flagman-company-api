from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session


def get_one_or_404(db: Session, stmt, not_found_detail: str):
    obj = db.execute(stmt).scalar_one_or_none()
    if obj is None:
        raise HTTPException(status_code=404, detail=not_found_detail)
    return obj
