from sqlalchemy.orm import Session
from models.Article import Article

class ArticleRepository:

    def get_by_id(self, db: Session, article_id: int) -> Article | None:
        return db.query(Article).filter(Article.id == article_id).first()

    def get_by_url(self, db: Session, url: str) -> Article | None:
        return db.query(Article).filter(Article.url == url).first()

    def get_user_articles(self, db: Session, user_id: int):
        return db.query(Article)\
                 .filter(Article.user_id == user_id)\
                 .order_by(Article.created_at.desc())\
                 .all()

    def create(self, db: Session, article: Article) -> Article:
        db.add(article)
        db.commit()
        db.refresh(article)
        return article

    def update(self, db: Session, article: Article) -> Article:
        db.commit()
        db.refresh(article)
        return article

    def delete(self, db: Session, article: Article) -> None:
        db.delete(article)
        db.commit()
