import json
import re
from typing import Dict
from groq import Groq
from core.config import settings
import time

class GroqService:
    def __init__(self):
        self.client = Groq(api_key=settings.GROQ_API_KEY)

    def generate_qcm(self, text: str, retries: int = 2) -> Dict:
       
        prompt = f"""
        Tu es un assistant pédagogique.
        Crée un QCM et des questions ouvertes à partir du texte suivant.
        
        Texte :
        {text}

        Règles :
        - Format JSON strict
        - "mcq" : questions à choix multiples, 4 options, 1 bonne réponse
        - "open_questions" : questions ouvertes
        - "difficulty" : nombre entre 0 (facile) et 1 (difficile)

        Format attendu :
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

        attempt = 0
        while attempt <= retries:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                temperature=0.3,
                max_tokens=800,
                messages=[{"role": "user", "content": prompt}]
            )

            response_text = response.choices[0].message.content.strip()
            print(f"[Groq Raw Response] Tentative {attempt+1} :\n{response_text}\n")

            if response_text.startswith("```"):
                response_text = "\n".join(response_text.split("\n")[1:])
            if response_text.endswith("```"):
                response_text = "\n".join(response_text.split("\n")[:-1])

            match = re.search(r"\{.*\}", response_text, re.DOTALL)
            if match:
                response_text = match.group(0)
                try:
                    qcm = json.loads(response_text)
                    return qcm
                except Exception as e:
                    print(f"[Groq JSON Error] Tentative {attempt+1} : {e}")
            else:
                print(f"[Groq No JSON Found] Tentative {attempt+1}")

            attempt += 1
            time.sleep(1)  

        raise ValueError(f"Groq n'a pas renvoyé un JSON valide après {retries+1} tentatives.\nRéponse finale brute : {response_text}")
