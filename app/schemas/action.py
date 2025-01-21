from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ArticleActionCreate(BaseModel):
    action_type: str
    content: str
    target_lang: Optional[str] = None

class ArticleActionOut(BaseModel):
    id: int
    action_type: str
    content: str
    target_lang: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True
