from core.agent import Agent
from core.memory import Memory
from core.cloud import CloudAI
from core.logger import logger
from models.local import LocalModel
from core.autonomous import AutonomousAgent
from core.plugin_manager import PluginManager
class Brain:

    def __init__(self):
        self.plugins = PluginManager()
        self.auto = AutonomousAgent()
        self.memory = Memory()
        self.agent = Agent()
        self.cloud = CloudAI()
        self.local = LocalModel()

        logger.info("SAARTHI FINAL BRAIN READY")

    # ================= MAIN =================
    def process(self, text: str):

    logger.info(f"INPUT: {text}")

    # 🔥 AUTONOMOUS MODE TRIGGER
    # Plugin trigger
    if "plugin" in text or "use tool" in text:

    parts = text.split(" ")

    if len(parts) >= 2:
        plugin_name = parts[1]

        return self.plugins.execute(plugin_name, text)

    return self.plugins.list_plugins()
    if "do task" in text or "complete" in text or "help me with" in text:
        return self.auto.run_task(text)

    intent = self.detect_intent(text)

    if intent in ["memory", "web", "system"]:
        return self.agent.execute(text, intent)

    return self.chat(text)

    # ================= INTENT =================
    def detect_intent(self, text: str):

        t = text.lower()

        if any(x in t for x in ["remember", "save", "note"]):
            return "memory"

        if any(x in t for x in ["search", "google", "internet"]):
            return "web"

        if any(x in t for x in ["open", "run", "start"]):
            return "system"

        return "chat"
    def learn_feedback(self, text, response, rating):

    self.memory.feedback(text, response, rating)
    # ================= CHAT =================
    def chat(self, text: str):
        best = self.memory.best_memories(3)

        memory_hint = "\n".join([f"- {m['value']}" for m in best])

        self.memory.add("user", text)

        history = self.memory.recent(5)

        context = "\n".join([f"{h['key']}: {h['value']}" for h in history])

        prompt = f"""
You are Saarthi AI.

Context:
{context}

User:
{text}

Answer clearly and simply.
"""

        # LOCAL FIRST
        response = self.local.generate(prompt)

        # CLOUD BACKUP
        if not response or len(response) < 5:
            response = self.cloud.generate(prompt)

        # Save learning data
        self.memory.add("conversation", f"{text} -> {response}", score=1)

        return response


brain = Brain()