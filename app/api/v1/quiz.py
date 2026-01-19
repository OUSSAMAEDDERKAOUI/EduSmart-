from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.quiz_service import AdaptiveQuizService
from core.dependencies import get_adaptive_quiz_service
from models import QuizAttempt

router = APIRouter(prefix="/quizzes", tags=["quizzes"])

@router.post("/generate/adaptive/{article_id}", response_model=dict)
def generate_adaptive_quiz(article_id: int, user_id: int,service : AdaptiveQuizService=Depends(get_adaptive_quiz_service), db: Session = Depends(get_db)):
  
    try:
        quiz = service.generate_quiz(db,user_id=user_id, article_id=article_id)
        return {
            "quiz_id": quiz.id,
            "score": quiz.score,
            "max_score": quiz.max_score,
            "details": quiz.details
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
