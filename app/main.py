from fastapi import FastAPI

from core.config import settings
from database import Base, engine
from api.health import router as health_router
from api.v1.auth import router as auth_router
import models.User
import models.Article
import models.Quiz_attempt
import models.ArticleAction

from api.v1.article import router as articles_router
from api.v1.quiz import router as quiz_router

app = FastAPI(title=settings.PROJECT_NAME)

@app.on_event("startup")
def on_startup():
    # Base.metadata.drop_all(bind=engine)  

    Base.metadata.create_all(bind=engine)


app.include_router(health_router)
app.include_router(auth_router)
app.include_router(articles_router)
app.include_router(quiz_router)

