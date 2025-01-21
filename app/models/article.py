from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
from enum import Enum as PyEnum

class SourceType(str, PyEnum):
    wikipedia = "wikipedia"
    pdf = "pdf"

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    url = Column(String, nullable=False)

    source_type = Column(
        Enum(SourceType, name="source_type"),
        default=SourceType.wikipedia,
        nullable=False
    )

    summary_content = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    owner = relationship("User", back_populates="articles")

    quiz_attempts = relationship(
        "QuizAttempt",
        back_populates="article",
        cascade="all, delete-orphan"
    )
    actions = relationship("ArticleAction", back_populates="article", cascade="all, delete-orphan")

