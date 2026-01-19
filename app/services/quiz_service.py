
from sqlalchemy.orm import Session
from models import QuizAttempt, Article
import json
from typing import Dict
import google.generativeai as genai
from core.config import settings
from services.llm_service import LlmService
from repositories.article_repository import ArticleRepository
from repositories.quiz_repository import QuizAttemptRepository
class AdaptiveQuizService:
    def __init__(self,gemini:LlmService,Article_Repository:ArticleRepository,quiz_Repository:QuizAttemptRepository):
        self.model=gemini
        self.Article_Repository=Article_Repository
        self.quiz_Repository=quiz_Repository
        
    def generate_quiz(self,  db: Session ,user_id: int, article_id: int) :
        article = self.Article_Repository.get_by_id(db,article_id)
        if not article:
            raise ValueError("Article non trouvé")

        qcm_json = self.generate_qcm(article.summary_content)
        total_difficulty = 0.0
        count=0
        total_score = 0
        total_time = 0.0
        max_score = len(qcm_json.get("mcq", [])) + len(qcm_json.get("open_questions", []))

        questions_details = []
        for q in qcm_json.get("mcq", []):
            user_answer = "A"  
            correct = user_answer == q["answer"]
            score = 1 if correct else 0
            total_score += score
            time_spent = 10.0  
            total_time += time_spent
            diff = q.get("difficulty", 0.5)   
            total_difficulty += diff
            count+=1


            questions_details.append({
                **q,
                "user_answer": user_answer,
                "correct": correct,
                "time_spent": time_spent,
                "feedback": f"Bonne réponse : {q['answer']}"
            })

        for q in qcm_json.get("open_questions", []):
            questions_details.append({**q, "time_spent": 10.0})
            diff = q.get("difficulty", 0.5)   
            total_difficulty += diff
            count+=1

        average_time = total_time / max(max_score, 1)
        difficulty_level = total_difficulty / max(count, 1)
        difficulty_level = round(difficulty_level, 2)

        quiz_attempt = QuizAttempt(
            user_id=user_id,
            article_id=article_id,
            score=total_score,
            max_score=max_score,
            details={"questions": questions_details},
            average_time=average_time,
            difficulty_level=difficulty_level  
        )
        quiz_attempt = self.quiz_Repository.create(db,quiz_attempt)

        return quiz_attempt


    def generate_qcm(self, text: str) -> Dict:
        prompt = f"""
    À partir du texte suivant, créer un QCM et des questions ouvertes.
    
    Texte :
    {text}
    "difficulty" doit être un nombre entre 0 (très facile) et 1 (très difficile)
    Format JSON strict :
    {{
        "mcq": [
            {{
                "question": "",
                "options": ["", "", "", ""],
                "answer": "",
                "difficulty": 0.0

            }}
        ],
        "open_questions": [
            {{
                "question": "",
                "answer": "",
                "difficulty": 0.0

            }}
        ]
    }}
    """
        response = self.model.model.generate_content(prompt)
        response_text = response.text.strip()
    
        if response_text.startswith("```"):
            response_text = "\n".join(response_text.split("\n")[1:])  
        if response_text.endswith("```"):
            response_text = "\n".join(response_text.split("\n")[:-1])  
    
        print("Réponse brute nettoyée :", response_text)
    
        try:
            return json.loads(response_text)
        except Exception as e:
            raise ValueError(f"Gemini n'a pas renvoyé un JSON valide : {e}\nRéponse brute: {response_text}")