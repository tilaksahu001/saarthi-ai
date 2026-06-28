import requests
from core.logger import logger


class CloudClient:

    def __init__(self, api_key=None):

        self.api_key = api_key or "YOUR_API_KEY"
        self.url = "https://api.openai.com/v1/chat/completions"

    def generate(self, prompt: str):

        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            payload = {
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": "You are Saarthi AI assistant."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7
            }

            response = requests.post(self.url, headers=headers, json=payload)
            data = response.json()

            return data["choices"][0]["message"]["content"]

        except Exception as e:
            logger.error(f"Cloud error: {e}")
            return "Cloud AI failed"