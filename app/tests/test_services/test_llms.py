# from unittest.mock import patch
# from services.quiz_service import AdaptiveQuizService


# @patch("services.quiz_service.GroqService")
# def test_generate_quiz_with_mocked_groq(mock_groq_class):
#     mock_instance = mock_groq_class.return_value
#     mock_instance.generate_qcm.return_value = {
#         "mcq": [
#             {
#                 "question": "Club actuel ?",
#                 "options": ["Real", "Juve", "Al-Nassr", "Sporting"],
#                 "answer": "Al-Nassr",
#                 "difficulty": 0.2
#             }
#         ],
#         "open_questions": []
#     }
#     mock_article_repo = MagicMock()
#     mock_quiz_repo = MagicMock()

#     service = AdaptiveQuizService(
#         groq_service=mock_groq,
#         article_repo=mock_article_repo,
#         quiz_repo=mock_quiz_repo
#     )
#     service = AdaptiveQuizService()
#     result = service.generate_quiz("texte test")

#     assert result["mcq"][0]["answer"] == "Al-Nassr"
# from unittest.mock import MagicMock
# from services.quiz_service import AdaptiveQuizService

# def test_generate_quiz_with_mocked_groq():
#     mock_groq = MagicMock()
#     mock_groq.generate_qcm.return_value = {
#         "mcq": [
#             {
#                 "question": "Club actuel ?",
#                 "options": ["Real", "Juve", "Al-Nassr", "Sporting"],
#                 "answer": "Al-Nassr",
#                 "difficulty": 0.2
#             }
#         ],
#         "open_questions": []
#     }

#     mock_article_repo = MagicMock()
#     mock_quiz_repo = MagicMock()
    
#     # 2a️⃣ Mock l'article retourné par get_by_id
#     mock_article_repo.get_by_id.return_value = MagicMock(summary_content="Résumé fictif")

#     service = AdaptiveQuizService(
#         groq_service=mock_groq,
#         article_repo=mock_article_repo,
#         quiz_repo=mock_quiz_repo
#     )

#     mock_db = MagicMock()
#     user_id = 1
#     article_id = 123

#     result = service.generate_quiz(
#         db=mock_db,
#         user_id=user_id,
#         article_id=article_id
#     )

#     assert "questions" in result.details
#     assert len(result.details["questions"]) == 1
#     assert result.details["questions"][0]["answer"] == "Al-Nassr"
    
#     mock_groq.generate_qcm.assert_called_once()
from unittest.mock import patch
import pytest
from unittest.mock import MagicMock, patch
from services.quiz_service import AdaptiveQuizService

@pytest.mark.parametrize("user_id, article_id", [(1, 123)])
def test_generate_quiz_with_patch(user_id, article_id):
    with patch("services.quiz_service.GroqService") as MockGroq, \
         patch("repositories.article_repository.ArticleRepository") as MockArticleRepo, \
         patch("repositories.quiz_repository.QuizAttemptRepository") as MockQuizRepo:

        mock_groq = MockGroq.return_value
        mock_groq.generate_qcm.return_value = {"mcq": [], "open_questions": []}

        mock_article_repo = MockArticleRepo.return_value
        mock_article_repo.get_by_id.return_value = MagicMock(summary_content="Résumé")

        mock_quiz_repo = MockQuizRepo.return_value
        mock_quiz_repo.create.return_value = MagicMock(score=1, max_score=2, details={})

        service = AdaptiveQuizService(
            groq_service=mock_groq,
            article_repo=mock_article_repo,
            quiz_repo=mock_quiz_repo
        )

        result = service.generate_quiz(db=MagicMock(), user_id=user_id, article_id=article_id)
        assert result.score == 1
