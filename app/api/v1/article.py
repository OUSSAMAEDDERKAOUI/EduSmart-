from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.article import ArticleCreate, ArticleOut
from models.Article import Article, SourceType
from repositories.article_repository import ArticleRepository
from services.wikipedia_service import WikipediaService
from services.summarization_service import SummarizationService
from services.translation_service import TranslationService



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


@router.post("/{article_id}/summary")
def generate_summary(
    article_id: int,
    level: str = "short",
    db: Session = Depends(get_db)
):
    article = article_repo.get_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article introuvable")

    summarizer = SummarizationService()
    summary = summarizer.summarize(article.summary_content, level)

    article.summary_content = summary
    article_repo.update(db, article)

    return {
        "article_id": article.id,
        "summary": summary
    }


@router.post("/{article_id}/translate")
def translate_article(
    article_id: int,
    target_lang: str,
    db: Session = Depends(get_db)
):
    article = article_repo.get_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article introuvable")

    text_to_translate = article.summary_content or article.content

    translator = TranslationService()
    translated_text = translator.translate(text_to_translate, target_lang)

    return {
        "article_id": article.id,
        "language": target_lang,
        "translation": translated_text
    }
