# ==============================
# SAARTHI AI V8 - WEB SEARCH MODULE
# ==============================

from core.logger import logger
from tools.web_search import search_web
from duckduckgo_search import DDGS

class WebSearch:

    def search(self, query: str, max_results: int = 5):

        results_list = []

        try:
            with DDGS() as ddgs:
                results = ddgs.text(query, max_results=max_results)

                for r in results:
                    results_list.append({
                        "title": r.get("title"),
                        "link": r.get("href"),
                        "snippet": r.get("body")
                    })

            return {
                "query": query,
                "results": results_list
            }

        except Exception as e:
            return {
                "query": query,
                "results": [],
                "error": str(e)
            }


web_search = WebSearch()
import requests

def search_web(query: str):

    try:
        url = f"https://duckduckgo.com/html/?q={query}"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers)

        return {
            "query": query,
            "results": [
                "Web search completed (basic mode)",
                "Upgrade needed for full parsing",
                "Connect API for real results"
            ]
        }

    except Exception as e:
        return {"query": query, "results": [str(e)]}

class WebSearch:
    def __init__(self):
        logger.info("WebSearch module initialized")

    # ==========================
    # MAIN SEARCH FUNCTION
    # ==========================
    def search(self, query: str):
        logger.info(f"Web search triggered: {query}")

        # Placeholder logic (real search will come later)
        results = self._fake_search(query)

        return results
    def _handle_web(self, user_input: str):

    result = search_web(user_input)

    return f"""
🌐 WEB RESULT

Query: {result['query']}

1. {result['results'][0]}
2. {result['results'][1]}
3. {result['results'][2]}
"""

    # ==========================
    # FAKE SEARCH ENGINE (TEMP)
    # ==========================
    def _fake_search(self, query: str):
        return {
            "query": query,
            "results": [
                f"Result 1 about {query}",
                f"Result 2 about {query}",
                f"Result 3 about {query}"
            ]
        }


# Singleton
web_search = WebSearch()