# from sqlalchemy import Column, Integer, ForeignKey, DateTime, JSON,Float
# from sqlalchemy.orm import relationship
# from sqlalchemy.sql import func
# from database import Base

# class QuizAttempt(Base):
#     __tablename__ = "quiz_attempts"

#     id = Column(Integer, primary_key=True, index=True)
#     score = Column(Integer, nullable=False)
#     max_score = Column(Integer, default=10)
    
    
#     details = Column(JSON, nullable=True)
    
#     submitted_at = Column(DateTime(timezone=True), server_default=func.now())
#     average_time = Column(Float, nullable=True)  
#     difficulty_level = Column(Float, nullable=True) 
#     user_id = Column(Integer, ForeignKey("users.id"))
#     article_id = Column(Integer, ForeignKey("articles.id"))

#     user = relationship("User", back_populates="quiz_attempts")
#     article = relationship("Article", back_populates="quiz_attempts")



# models/QuizAttempt.py
from sqlalchemy import Column, Integer, ForeignKey, DateTime, JSON, Float, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"

    id = Column(Integer, primary_key=True, index=True)
    score = Column(Integer, default=0)
    max_score = Column(Integer, default=0)
    status = Column(String, default="pending")  
    details = Column(JSON, nullable=True)       
    average_time = Column(Float, nullable=True)
    difficulty_level = Column(Float, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    article_id = Column(Integer, ForeignKey("articles.id"))
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="quiz_attempts")
    article = relationship("Article", back_populates="quiz_attempts")
