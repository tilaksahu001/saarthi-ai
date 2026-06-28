# ==============================
# SAARTHI AI V8 - OLLAMA CLIENT (SMART MODE)
# ==============================

import subprocess
from core.logger import logger


class OllamaClient:

    def __init__(self):
        self.default_model = "llama3"

    def generate(self, prompt: str, mode: str = "chat"):

        try:
            model = self.default_model

            if mode == "reasoning":
                model = "deepseek-r1"
            elif mode == "fast":
                model = "tinyllama"

            # SMART SYSTEM PROMPT
            system_prompt = """
You are Saarthi AI, a helpful intelligent assistant.
Give clear, structured, short but useful answers.
Avoid unnecessary long text or repetition.
Be practical and easy to understand.
"""

            full_prompt = system_prompt + "\nUser: " + prompt

            logger.info(f"Model: {model}")

            result = subprocess.run(
                ["ollama", "run", model, full_prompt],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                logger.error(result.stderr)
                return "Model error occurred"

            return result.stdout.strip()

        except Exception as e:
            logger.error(f"Ollama error: {e}")
            return "AI system not available"