# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from database import get_db
# from services.quiz_service import AdaptiveQuizService
from core.dependencies import get_adaptive_quiz_service
# from models import QuizAttempt

# router = APIRouter(prefix="/quizzes", tags=["quizzes"])

# @router.post("/generate/adaptive/{article_id}", response_model=dict)
# def generate_adaptive_quiz(article_id: int, user_id: int,service : AdaptiveQuizService=Depends(get_adaptive_quiz_service), db: Session = Depends(get_db)):
  
#     try:
#         quiz = service.generate_quiz(db,user_id=user_id, article_id=article_id)
#         return {
#             "quiz_id": quiz.id,
#             "score": quiz.score,
#             "max_score": quiz.max_score,
#             "details": quiz.details
#         }
#     except ValueError as e:
#         raise HTTPException(status_code=404, detail=str(e))



# api/quiz.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.quiz_service import AdaptiveQuizService
from repositories.quiz_repository import QuizAttemptRepository
from core.dependencies import get_current_user, get_llm_service, get_article_repository,get_llm_groq_service
from services.llm_service import LlmService
from services.groq_service import GroqService
from repositories.article_repository import ArticleRepository
from repositories.quiz_repository import QuizAttemptRepository
from schemas.quiz import QuizSubmitIn  


router = APIRouter(prefix="/quizzes", tags=["Quizzes"])
quiz_repo = QuizAttemptRepository()

@router.post("/generate/{article_id}")

def generate_quiz(article_id: int, user_id: int,service : AdaptiveQuizService=Depends(get_adaptive_quiz_service), db: Session = Depends(get_db)):

    article_repo = get_article_repository()
    article = article_repo.get_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article introuvable")


    quiz = service.generate_quiz(db, user_id, article_id)
    return {"quiz_id": quiz.id, "questions": quiz.details["questions"]}



quiz_repo = QuizAttemptRepository()

@router.post("/submit/{quiz_id}")
def submit_quiz(
    quiz_id: int,
    request: QuizSubmitIn,  
    db: Session = Depends(get_db),
    service : AdaptiveQuizService=Depends(get_adaptive_quiz_service),):
    quiz = quiz_repo.get_by_id(db, quiz_id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz introuvable")

    quiz = service.submit_quiz(db, quiz, request.user_answers)  

    return {
        "score": quiz.score,
        "max_score": quiz.max_score,
        "details": quiz.details,
        "questions": quiz.details.get("questions", [])  

    }



@router.get("/{user_id}/my-results")
def my_results(
    user_id:int,
    db: Session = Depends(get_db),
    # user = Depends(get_current_user), 
    service : AdaptiveQuizService=Depends(get_adaptive_quiz_service)

):
    quizzes = service.get_user_results(db,user_id)

    return [
        {
            "id": q.id,
            "article_title": q.article.title,
            "score": q.score,
            "max_score": q.max_score,
            "submitted_at": q.submitted_at,
            "details": q.details
        }
        for q in quizzes
    ]
