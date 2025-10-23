from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from databaseCon import get_db
from model.user_request import UserCreateRequest
from model.user import User
import bcrypt

router = APIRouter()

@router.get("/get")
async def get_user_by_name(username: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user.id, "username": user.username}

@router.post("/create")
async def create_user(user_req: UserCreateRequest, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == user_req.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = User(username=user_req.username)
    new_user.hash_password = hash_password(user_req.password)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"id": new_user.id, "username": new_user.username}

def hash_password(plain_password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(plain_password.encode('utf-8'), salt)
    return hashed.decode('utf-8')
