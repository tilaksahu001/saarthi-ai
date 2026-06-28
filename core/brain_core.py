from core.logger import logger
from core.memory_manager import memory_manager
from models.ollama_client import OllamaClient
from core.agent import Agent
from core.agent import AutoAgent
from models.cloud_client import CloudClient

class BrainCore:

    def __init__(self):
        self.cloud = CloudClient()
        self.agent = AutoAgent()
        self.agent = Agent()
        self.model = OllamaClient()
        logger.info("BrainCore initialized")

    def process(self, user_input: str):

    try:
        logger.info(f"INPUT: {user_input}")

        intent, mode = self._reason(user_input)

        # MEMORY / WEB / SYSTEM → AUTO AGENT
        if intent in ["memory", "web", "system"]:
            return self.agent.execute(user_input, intent)

        # CHAT MODE
        return self._handle_chat(user_input, mode)

    except Exception as e:
        logger.error(f"PROCESS ERROR: {e}")
        return "⚠ AI encountered an error, please try again."

    # AGENT EXECUTION LAYER
    if intent in ["memory", "web", "system"]:
        return self.agent.run(intent, user_input)

    return self._handle_chat(user_input, mode)
    def process(self, user_input: str):

    logger.info(f"User Input: {user_input}")

    intent, mode = self._reason(user_input)

    # AUTO AGENT ACTIVATION
    if intent in ["memory", "web", "system"]:
        return self.agent.execute(user_input, intent)

    return self._handle_chat(user_input, mode)

    def _reason(self, text: str):

    text = text.lower()

    # default
    intent = "chat"
    mode = "chat"

    # MEMORY
    if any(word in text for word in ["remember", "save", "note"]):
        intent = "memory"

    # WEB
    elif any(word in text for word in ["search", "google", "internet", "news"]):
        intent = "web"
        mode = "fast"

    # SYSTEM CONTROL
    elif any(word in text for word in ["open", "run", "start", "launch"]):
        intent = "system"

    # COMPLEX QUERY → reasoning mode
    elif len(text.split()) > 15:
        mode = "reasoning"

    return intent, mode
    def _handle_chat(self, user_input: str, mode: str):

        memory_manager.add_memory("user", user_input)

        history = memory_manager.get_all_memory()[-6:]

        context = "\n".join(
            f"{i.get('key')}: {i.get('value')}"
            for i in history if i.get("value")
        )

       prompt = f"""
You are Saarthi AI, a smart assistant.

You are in {mode} mode.

Conversation context:
{context}

User message:
{user_input}

Rules:
- Understand context before answering
- Be clear and direct
- Avoid unnecessary explanation
- If unsure, say "I am not sure"
- Think internally but respond simply
"""

        # try local model first
response = self.model.generate(prompt, mode=mode)

# if weak or empty → cloud backup
if not response or len(response) < 10:
    response = self.cloud.generate(prompt)

        memory_manager.add_memory("ai", response)

        return response

    def _handle_memory(self, user_input: str):
        memory_manager.add_memory("note", user_input)
        return "Saved."

    def _handle_system(self, user_input: str):
        return "System module disabled for stability"


brain_core = BrainCore()
