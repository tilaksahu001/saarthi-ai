# ==============================
# SAARTHI AI V8 - MODEL MANAGER
# ==============================

from core.logger import logger
from models.ollama_client import OllamaClient


class ModelManager:
    def __init__(self):
        self.client = OllamaClient()

        self.models = {
            "chat": "qwen2.5:1.5b",
            "fast": "tinyllama",
            "reasoning": "deepseek-r1:1.5b"
        }

        logger.info("Model Manager initialized")

    # ==========================
    # MAIN ROUTER
    # ==========================
    def generate(self, prompt: str, mode: str = "chat") -> str:

        model = self._select_model(mode)

        logger.info(f"Using model: {model} | Mode: {mode}")

        response = self.client.generate(prompt, model=model)

        return response

    # ==========================
    # SMART MODEL SELECTION
    # ==========================
    def _select_model(self, mode: str):

        mode = mode.lower()

        if mode == "fast":
            return self.models["fast"]

        if mode == "reasoning":
            return self.models["reasoning"]

        return self.models["chat"]


# Singleton
model_manager = ModelManager()