
import requests
from utils.session import init_session, is_authenticated, st

BASE_URL = "http://localhost:8000"  

def get_headers():
    init_session()
    headers = {"Content-Type": "application/json"}
    if is_authenticated():
        headers["Authorization"] = f"Bearer {st.session_state.token}"
    return headers

def get(endpoint):
    return requests.get(f"{BASE_URL}{endpoint}", headers=get_headers())

def post(endpoint, json=None):
    return requests.post(f"{BASE_URL}{endpoint}", json=json, headers=get_headers())
