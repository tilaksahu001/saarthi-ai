"""
Saarthi AI V8
tools/tool_registry.py

Central tool system for AI agent.
Manages all tools like web, memory, automation (future).
"""

from core.logger import logger


class ToolRegistry:
    def __init__(self):
        self.tools = {}

    # =========================
    # REGISTER TOOL
    # =========================

    def register(self, name, function):
        self.tools[name] = function
        logger.info(f"Tool registered: {name}")

    # =========================
    # GET TOOL
    # =========================

    def get(self, name):
        return self.tools.get(name, None)

    # =========================
    # RUN TOOL
    # =========================

    def run(self, name, data):
        try:
            if name not in self.tools:
                return f"Tool '{name}' not found"

            return self.tools[name](data)

        except Exception as e:
            logger.error(f"Tool error: {e}")
            return f"Tool execution failed: {e}"

    # =========================
    # LIST TOOLS
    # =========================

    def list_tools(self):
        return list(self.tools.keys())