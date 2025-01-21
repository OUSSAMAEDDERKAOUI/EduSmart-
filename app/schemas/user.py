from pydantic import BaseModel, EmailStr,Field
from enum import Enum
from datetime import datetime
from typing import Optional,List

class UserRole(str, Enum):
    user = "user"
    admin = "admin"


class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: UserRole = UserRole.user
    is_active: bool = True


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(..., max_length=100)  

class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., max_length=100)

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
    role: Optional[UserRole] = None

class ArticleOut(BaseModel):
    id: int
    title: str
    action: str
    created_at: Optional[datetime]

    class Config:
        orm_mode = True

class UserOut(UserBase):
    id: int
    created_at: datetime
    articles: List[ArticleOut] = []  
    class Config:
        from_attributes = True  



class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: int          
    role: UserRole

