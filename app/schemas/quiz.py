from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class QuizAttemptBase(BaseModel):
    score: int
    max_score: int = 10
    details: Optional[Dict[str, Any]] = None
    difficulty_level:float = 0
    average_time : float = 0

class QuizAttemptCreate(QuizAttemptBase):
    user_id: int
    article_id: int

class QuizAttemptUpdate(BaseModel):
    score: Optional[int] = None
    max_score: Optional[int] = None
    details: Optional[Dict[str, Any]] = None

class QuizAttemptOut(QuizAttemptBase):
    id: int
    submitted_at: datetime
    user_id: int
    article_id: int

    class Config:
        from_attributes = True  

