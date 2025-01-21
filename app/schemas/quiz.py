
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime

class MCQQuestion(BaseModel):
    question: str
    options: List[str]
    answer: str
    difficulty: float = Field(0.5, ge=0, le=1) 

class OpenQuestion(BaseModel):
    question: str
    answer: str
    difficulty: float = Field(0.5, ge=0, le=1)

class QuizQuestions(BaseModel):
    mcq: List[MCQQuestion]
    open_questions: List[OpenQuestion]

class QuizAttemptOut(BaseModel):
    id: int
    user_id: int
    article_id: int
    score: int
    max_score: int
    status: str
    details: Dict  
    average_time: Optional[float]
    difficulty_level: Optional[float]
    submitted_at: datetime

    class Config:
        from_attributes = True

class QuizGenerateIn(BaseModel):
    article_id: int

class QuizSubmitAnswer(BaseModel):
    question_idx: int
    answer: str

class QuizSubmitIn(BaseModel):
    user_answers: List[QuizSubmitAnswer]
