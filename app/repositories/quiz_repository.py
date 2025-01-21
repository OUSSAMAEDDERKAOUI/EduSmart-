
from sqlalchemy.orm import Session
from models.Quiz_attempt import QuizAttempt

class QuizAttemptRepository:
    def get_by_id(self, db: Session, quiz_id: int) -> QuizAttempt | None:
        return db.query(QuizAttempt).filter(QuizAttempt.id == quiz_id).first()

    def create(self, db: Session, quiz: QuizAttempt) -> QuizAttempt:
        db.add(quiz)
        db.commit()
        db.refresh(quiz)
        return quiz

    def update(self, db: Session, quiz: QuizAttempt) -> QuizAttempt:
        db.commit()
        db.refresh(quiz)
        return quiz
