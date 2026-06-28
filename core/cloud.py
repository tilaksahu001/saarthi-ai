import requests


class CloudAI:

    def __init__(self):
        self.key = "YOUR_API_KEY"

    def generate(self, prompt):

        try:
            res = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o-mini",
                    "messages": [{"role": "user", "content": prompt}]
                }
            )

            return res.json()["choices"][0]["message"]["content"]

        except:
            return None