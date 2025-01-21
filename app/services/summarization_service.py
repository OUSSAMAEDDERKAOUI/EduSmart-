from groq import Groq
from core.config import settings


class SummarizationService:
    def __init__(self):
        self.client = Groq(api_key=settings.GROQ_API_KEY)

    def summarize(
        self,
        text: str,
        level: str = "short"  
    ) -> str:
        length_instruction = {
            "short": "Résumé très court (5–6 phrases)",
            "medium": "Résumé structuré et clair (10–12 phrases)"
        }.get(level, "Résumé court")

        prompt = f"""
                    Tu es un assistant pédagogique.
                    {length_instruction}
                    
                    Texte source :
                    {text}
                    
                    Règles :
                    - Langue : français
                    - Clair, factuel
                    - Pas de markdown
                  """

        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            temperature=0.3,
            max_tokens=500,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content.strip()
