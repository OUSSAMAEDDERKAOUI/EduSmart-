from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import get_db
from core.jwt import decode_access_token
# from repositories.user_repository import get_by_id
from  repositories.article_repository import ArticleRepository
from  repositories.quiz_repository import QuizAttemptRepository

from services.llm_service import LlmService
from services.quiz_service import AdaptiveQuizService
from services.groq_service import GroqService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        )

    user = get_user_by_id(db, payload.get("sub"))
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


def admin_required(current_user=Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return current_user


def get_llm_service():
    return LlmService()
def get_llm_groq_service():
    return GroqService()

def get_article_repository():
    return ArticleRepository()

def get_quiz_repository():
    return QuizAttemptRepository()

def get_adaptive_quiz_service(
    groq:GroqService=Depends(get_llm_groq_service),
    # gemini:LlmService=Depends(get_llm_service),
    article_repository:ArticleRepository=Depends(get_article_repository),
    quiz_repository:QuizAttemptRepository=Depends(get_quiz_repository)
    ):
    return AdaptiveQuizService(groq,article_repository,quiz_repository)


