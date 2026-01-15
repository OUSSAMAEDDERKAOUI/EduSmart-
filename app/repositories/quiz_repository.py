from sqlalchemy.orm import Session
from models.Quiz_attempt import QuizAttempt

class QuizAttemptRepository:

    def get_by_id(self, db: Session, quiz_id: int) -> QuizAttempt | None:
        return db.query(QuizAttempt).filter(QuizAttempt.id == quiz_id).first()

    def get_user_attempts(self, db: Session, user_id: int):
        return db.query(QuizAttempt)\
                 .filter(QuizAttempt.user_id == user_id)\
                 .order_by(QuizAttempt.submitted_at.desc())\
                 .all()

    def get_article_attempts(self, db: Session, article_id: int):
        return db.query(QuizAttempt)\
                 .filter(QuizAttempt.article_id == article_id)\
                 .all()

    def create(self, db: Session, quiz_attempt: QuizAttempt) -> QuizAttempt:
        db.add(quiz_attempt)
        db.commit()
        db.refresh(quiz_attempt)
        return quiz_attempt
