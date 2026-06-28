"""
Saarthi AI V8
core/conversation_manager.py

Short-term conversation memory system.
Handles chat history + context formatting for AI brain.
"""

import json
import os
from core.logger import logger

CHAT_FILE = "memory/chat_history.json"


class ConversationManager:
    def __init__(self):
        os.makedirs("memory", exist_ok=True)

        if not os.path.exists(CHAT_FILE):
            with open(CHAT_FILE, "w") as f:
                json.dump([], f)

    # =========================
    # LOAD CHAT HISTORY
    # =========================

    def load_history(self):
        try:
            with open(CHAT_FILE, "r") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Chat load error: {e}")
            return []

    # =========================
    # SAVE MESSAGE
    # =========================

    def save_history(self, history):
        try:
            with open(CHAT_FILE, "w") as f:
                json.dump(history, f, indent=4)
        except Exception as e:
            logger.error(f"Chat save error: {e}")

    # =========================
    # ADD USER MESSAGE
    # =========================

    def add_user_message(self, message):
        history = self.load_history()

        history.append({
            "role": "user",
            "message": message
        })

        self.save_history(history)

    # =========================
    # ADD AI MESSAGE
    # =========================

    def add_ai_message(self, message):
        history = self.load_history()

        history.append({
            "role": "assistant",
            "message": message
        })

        self.save_history(history)

    # =========================
    # FORMAT FOR AI PROMPT
    # =========================

    def format_for_prompt(self, limit=10):
        history = self.load_history()

        recent = history[-limit:]

        formatted = []

        for item in recent:
            role = "User" if item["role"] == "user" else "Saarthi"
            formatted.append(f"{role}: {item['message']}")

        return "\n".join(formatted)

    # =========================
    # CLEAR CHAT
    # =========================

    def clear_history(self):
        self.save_history([])


# Singleton
conversation_manager = ConversationManager()