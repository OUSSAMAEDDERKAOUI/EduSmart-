from api.client import post
from utils.session import init_session


def login_api(email: str, password: str) -> dict:
    
    init_session()

    response = post(
        "/auth/login",
        json={
            "email": email,
            "password": password
        }
    )

    if response.status_code != 200:
        raise Exception("Email ou mot de passe incorrect")

    data = response.json()

    # Sécurité minimale
    required_fields = ["access_token", "user_id", "username", "role","articles","token_type"]
    for field in required_fields:
        if field not in data:
            raise Exception("Réponse API invalide")

    return data
