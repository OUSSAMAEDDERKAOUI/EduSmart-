from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.user import UserCreate, UserLogin, UserOut
from models.User import User
from core.security import hash_password, verify_password
from core.jwt import create_access_token
from repositories.user_repository import UserRepository

get_by_email = UserRepository.get_by_email
create_user = UserRepository.create
router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserOut)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    if get_by_email(db, user_in.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        username=user_in.username,
        email=user_in.email,
        hashed_password=hash_password(user_in.password),
        role="user",
    )

    return create_user(db, user)

@router.post("/login")
def login(user_in: UserLogin, db: Session = Depends(get_db)):
    user = get_by_email(db, user_in.email)
    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    token = create_access_token({"sub": user.id})
    # return {
    #     "access_token": token,
    #     "token_type": "bearer",
    # }
    return {
    "access_token": token,
    "token_type": "bearer",
    "user_id": user.id,       
    "username": user.username ,
    "role":user.role,
    "articles":user.articles
    }

