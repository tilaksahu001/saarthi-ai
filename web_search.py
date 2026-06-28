"""
Saarthi AI V8
web_search.py

Simple offline-friendly web search module (DuckDuckGo).
"""

from ddgs import DDGS
from core.logger import logger


def search_web(query, max_results=5):
    results_list = []

    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=max_results)

            for r in results:
                results_list.append({
                    "title": r.get("title", ""),
                    "url": r.get("href", ""),
                    "body": r.get("body", "")
                })

        logger.info(f"Web search done: {query}")

    except Exception as e:
        logger.error(f"Web search error: {e}")

    return results_list