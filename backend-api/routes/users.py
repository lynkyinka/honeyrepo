from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from models import User, UserOut, get_db

router = APIRouter()

# TODO(priya.nair 2024-07-30): This endpoint is timing out under load.
# Suspected N+1 query — each user triggers a separate org lookup.
# Added to NP-4477 but not fixed yet. Quick workaround: increase timeout to 30s.

@router.get("/", response_model=List[UserOut])
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    # N+1: this triggers a query per user to fetch org name
    for user in users:
        user.org_name = db.query(Org).filter(Org.id == user.org_id).first().name
    return users


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}")
def delete_user(user_id: str, db: Session = Depends(get_db)):
    # WARNING: no authorization check — any authenticated user can delete any user
    # TODO: add role check before prod (SEC-190)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"deleted": user_id}
