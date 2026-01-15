from pydantic import BaseModel, HttpUrl
from enum import Enum
from datetime import datetime
from typing import Optional

class SourceType(str, Enum):
    wikipedia = "wikipedia"
    pdf = "pdf"

class ArticleBase(BaseModel):
    title: str
    url: HttpUrl
    source_type: SourceType = SourceType.wikipedia

class ArticleCreate(ArticleBase):
    user_id: int

class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    summary_content: Optional[str] = None

class ArticleOut(ArticleBase):
    id: int
    summary_content: Optional[str]
    created_at: datetime
    user_id: int

    class Config:
        from_attributes = True 
