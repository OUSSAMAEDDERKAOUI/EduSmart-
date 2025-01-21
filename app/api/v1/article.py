from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.article import ArticleCreate, ArticleOut
from schemas.action import  ArticleActionOut
from models.User import User
from models.ArticleAction import ArticleAction
from models.Article import Article, SourceType
from repositories.article_repository import ArticleRepository
from services.wikipedia_service import WikipediaService
from services.summarization_service import SummarizationService
from services.translation_service import TranslationService
# from services.user_service import UserService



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

# @router.get("/articles_by_user",response_model=ArticleOut)
# def get_articles_by_user(user_id:int,user:UserOut=Depends(),db:Session=Depends(get_db)):


# from auth import get_current_user  

# @router.get("/me", response_model=UserOut)
# def get_current_user_with_articles(
#     current_user: User = Depends(get_current_user),
#     db: Session = Depends(get_db)
# ):
#     user = db.query(User).filter(User.id == current_user.id).first()
#     return user



# @router.post("/{article_id}/summary")
# def generate_summary(
#     article_id: int,
#     level: str = "short",
#     db: Session = Depends(get_db)
# ):
#     article = article_repo.get_by_id(db, article_id)
#     if not article:
#         raise HTTPException(status_code=404, detail="Article introuvable")

#     summarizer = SummarizationService()
#     summary = summarizer.summarize(article.summary_content, level)

#     article.summary_content = summary
#     article_repo.update(db, article)

#     return {
#         "article_id": article.id,
#         "summary": summary
#     }


from core.dependencies import get_current_user

@router.post("/{article_id}/summary", response_model=ArticleActionOut)
def generate_summary(
    article_id: int,
    level: str = "short",
    db: Session = Depends(get_db),
):
    article = article_repo.get_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article introuvable")

    summarizer = SummarizationService()
    summary = summarizer.summarize(article.summary_content, level)

    action = ArticleAction(
        article_id=article.id,
        user_id=article.user_id,   
        action_type="summary",
        content=summary
    )
    db.add(action)
    db.commit()
    db.refresh(action)

    return action









@router.post("/{article_id}/translate")
def translate_article(
    article_id: int,
    target_lang: str,
    db: Session = Depends(get_db)
):
    article = article_repo.get_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article introuvable")
        
    existing = db.query(ArticleAction).filter_by(
        article_id=article.id,
        action_type="translate",
    target_lang=target_lang
    ).first()
    
    if existing:
        return existing

    text_to_translate = article.summary_content or article.content

    translator = TranslationService()
    translated_text = translator.translate(text_to_translate, target_lang)

    action= ArticleAction(
        article_id= article.id,
        user_id=article.user_id,
        action_type="translate",
        content=translated_text,
        target_lang=target_lang
    )
    db.add(action)
    db.commit()
    db.refresh(action)
    return action













# @router.post("/{article_id}/translate")
# def translate_article(
#     article_id: int,
#     target_lang: str,
#     db: Session = Depends(get_db)
# ):
#     article = article_repo.get_by_id(db, article_id)
#     if not article:
#         raise HTTPException(status_code=404, detail="Article introuvable")

#     text_to_translate = article.summary_content or article.content

#     translator = TranslationService()
#     translated_text = translator.translate(text_to_translate, target_lang)

#     return {
#         "article_id": article.id,
#         "language": target_lang,
#         "translation": translated_text
#     }
