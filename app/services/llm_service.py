# LLM service placeholder (Groq / Gemini integrations)
from core.config import settings
import google.generativeai as genai

class LlmService():
    def __init__(self):
        
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        self.model= genai.GenerativeModel(model_name="models/gemini-flash-latest")
