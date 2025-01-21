import requests
from utils.session import init_session, is_authenticated, st
from api.client import get

BASE_URL = "http://localhost:8000/quizzes"

def get_headers():
    init_session()
    headers = {"Content-Type": "application/json"}
    if is_authenticated():
        headers["Authorization"] = f"Bearer {st.session_state.token}"
    return headers

def generate_quiz(article_id: int, user_id: int):
    
    response = requests.post(
        f"{BASE_URL}/generate/{article_id}?user_id={user_id}",
        headers=get_headers()
    )
    response.raise_for_status()
    return response.json()



def submit_quiz(quiz_id: int, answers: list, token: str = None) -> dict:
    url = f"{BASE_URL}/submit/{quiz_id}"
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    payload = {"user_answers": answers}  
    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()
    return response.json()


def get_my_results(user_id: int):
    url = f"/quizzes/{user_id}/my-results"  
    response = get(url)
    response.raise_for_status()
    return response.json()
