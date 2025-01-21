
from sqlalchemy.orm import Session
from repositories.article_repository import ArticleRepository
from repositories.quiz_repository import QuizAttemptRepository
from models import QuizAttempt
from typing import Dict
from services.groq_service import GroqService

class AdaptiveQuizService:
    def __init__(self, groq_service: GroqService, article_repo: ArticleRepository, quiz_repo: QuizAttemptRepository):
        self.groq_service = groq_service
        self.article_repo = article_repo
        self.quiz_repo = quiz_repo

    def generate_quiz(self, db: Session, user_id: int, article_id: int) -> QuizAttempt:
        article = self.article_repo.get_by_id(db, article_id)
        if not article:
            raise ValueError("Article non trouvé")

        qcm_json = self.groq_service.generate_qcm(article.summary_content)

        total_score = 0
        total_time = 0.0
        total_difficulty = 0.0
        questions_details = []

        max_score = len(qcm_json.get("mcq", [])) + len(qcm_json.get("open_questions", []))

        for q in qcm_json.get("mcq", []):
            user_answer = "A" 
            correct = user_answer == q["answer"]
            score = 1 if correct else 0
            total_score += score
            time_spent = 10.0
            total_time += time_spent
            total_difficulty += q.get("difficulty", 0.5)

            questions_details.append({
                **q,
                "user_answer": user_answer,
                "correct": correct,
                "time_spent": time_spent,
                "feedback": f"Bonne réponse : {q['answer']}"
            })

        for q in qcm_json.get("open_questions", []):
            questions_details.append({**q, "time_spent": 10.0})
            total_difficulty += q.get("difficulty", 0.5)

        average_time = total_time / max(max_score, 1)
        difficulty_level = round(total_difficulty / max(len(questions_details), 1), 2)

        quiz_attempt = QuizAttempt(
            user_id=user_id,
            article_id=article_id,
            score=total_score,
            max_score=max_score,
            details={"questions": questions_details},
            average_time=average_time,
            difficulty_level=difficulty_level
        )

        return self.quiz_repo.create(db, quiz_attempt)

   



    def submit_quiz(self, db, quiz, user_answers):
        questions = quiz.details.get("questions", [])  

        total_score = 0
        for ans in user_answers:
            idx = ans.question_idx
            user_answer = ans.answer
            question = questions[idx]

            correct = (user_answer.strip().lower() == question["answer"].strip().lower())
            question["user_answer"] = user_answer
            question["correct"] = correct
            total_score += 1 if correct else 0

            question["feedback"] = f"Bonne réponse : {question['answer']}"

        quiz.score = total_score
        quiz.max_score = len(questions)
        quiz.status="submitted"
        db.commit()
        db.refresh(quiz)

        return quiz

    def get_user_results(self, db: Session, user_id: int):
        return (
            db.query(QuizAttempt)
            .filter(
                QuizAttempt.user_id == user_id,
                QuizAttempt.status == "submitted"
            )
            .order_by(QuizAttempt.submitted_at.desc())
            .all()
        )
