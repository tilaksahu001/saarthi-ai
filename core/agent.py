from tools.web import web_search
from tools.system import system_control
from core.memory import Memory


class Agent:

    def __init__(self):
        self.memory = Memory()

    def execute(self, text, intent):

        if intent == "memory":
            self.memory.add("note", text)
            return "Saved in memory"

        if intent == "web":
            return web_search(text)

        if intent == "system":
            return system_control(text)

        return "No action"