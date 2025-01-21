from api.client import get, post

BASE_ENDPOINT = "/articles"

def create_article(payload):
    
    response = post(BASE_ENDPOINT + "/", json=payload)
    response.raise_for_status()
    return response.json()

def generate_summary(article_id, level="short"):
    
    # response = post(f"{BASE_ENDPOINT}/{article_id}/summary", json={"level": level})
    response = post(f"/articles/{article_id}/summary", json={"level": level})

    response.raise_for_status()
    return response.json()

def translate_article(article_id, target_lang="fr"):
    response = post(f"{BASE_ENDPOINT}/{article_id}/translate?target_lang={target_lang}")
    response.raise_for_status()
    return response.json()

def list_articles():
    response = get(BASE_ENDPOINT + "/")  
    response.raise_for_status()
    return response.json()
