from sqlalchemy.orm import Session
from models.User import User

class UserRepository:

    def get_by_id(self, db: Session, user_id: int) -> User | None:
        return db.query(User).filter(User.id == user_id).first()

    def get_by_email(self, db: Session, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()

    def get_by_username(self, db: Session, username: str) -> User | None:
        return db.query(User).filter(User.username == username).first()

    def get_all(self, db: Session):
        return db.query(User).all()

    def create(self, db: Session, user: User) -> User:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    def update(self, db: Session, user: User) -> User:
        db.commit()
        db.refresh(user)
        return user
    def delete(self, db: Session, user: User) -> None:
        db.delete(user)
        db.commit()
