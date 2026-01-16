from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.article import ArticleCreate, ArticleOut
from models.Article import Article, SourceType
from repositories.article_repository import ArticleRepository
from services.wikipedia_service import WikipediaService

router = APIRouter(
    prefix="/articles",
    tags=["Articles"]
)

article_repo = ArticleRepository()

@router.post("/", response_model=ArticleOut)
def create_article(
    data: ArticleCreate,
    db: Session = Depends(get_db)
):
    url_str = str(data.url)

    existing = article_repo.get_by_url(db, url_str)
    if existing:
        raise HTTPException(status_code=400, detail="Article déjà existant")

    if data.source_type == SourceType.wikipedia:
        try:
            content = WikipediaService.fetch_content(url_str)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
    else:
        content = None

    article = Article(
        title=data.title,
        url=url_str,
        source_type=data.source_type,
        summary_content=content,
        user_id=data.user_id
    )

    return article_repo.create(db, article)
