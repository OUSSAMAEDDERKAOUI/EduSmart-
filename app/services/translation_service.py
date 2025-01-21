import google.generativeai as genai
from core.config import settings


class TranslationService:
    def __init__(self):
        # genai.configure(api_key=settings.GOOGLE_API_KEY)
        # self.model = genai.GenerativeModel("gemini-1.5-flash")

        genai.configure(api_key=settings.GOOGLE_API_KEY)

        self.model = genai.GenerativeModel(
            model_name="models/gemini-flash-latest"
        )

        response = self.model.generate_content("Résume ce texte")
        print(response.text)


    def translate(self, text: str, target_lang: str) -> str:
        prompt = f"""
                        Traduire fidèlement le texte suivant vers la langue : {target_lang}

                        Texte :
                        {text}

                        Règles :
                        - Respect du sens
                        - Pas de résumé
                        - Langage naturel
                  """

        response = self.model.generate_content(prompt)
        return response.text.strip()
        
