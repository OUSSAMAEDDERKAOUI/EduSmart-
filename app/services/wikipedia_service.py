import wikipedia
from urllib.parse import urlparse, unquote
import re

class WikipediaService:

    IGNORED_SECTIONS = [
        "Références",
        "Bibliographie",
        "Voir aussi",
        "Notes et références",
        "Articles connexes"
    ]

    @staticmethod
    def fetch_content(url: str, lang: str = "fr", max_sections: int = 5) -> str:
        wikipedia.set_lang(lang)
        parsed = urlparse(url)
        title = unquote(parsed.path.split("/")[-1]).replace("_", " ")

        try:
            page = wikipedia.page(title)
            content = page.content

            sections = re.split(r"\n={2,} (.*?) ={2,}\n", content)

            filtered_sections = []
            for sec in sections:
                if any(ignored.lower() in sec.lower() for ignored in WikipediaService.IGNORED_SECTIONS):
                    continue

                sec = re.sub(r"\[\d+\]", "", sec)
                sec = re.sub(r"\n+", "\n", sec).strip()
                
                if sec:
                    filtered_sections.append(sec)

                if len(filtered_sections) >= max_sections:
                    break

            return "\n\n".join(filtered_sections)

        except wikipedia.exceptions.DisambiguationError as e:
            options = ", ".join(e.options[:5])
            raise ValueError(f"Article ambigu, veuillez préciser le titre. Exemples: {options}")
        except wikipedia.exceptions.PageError:
            raise ValueError("Article Wikipédia introuvable")
        except Exception as e:
            raise ValueError(f"Erreur inattendue: {str(e)}")
