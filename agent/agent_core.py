"""
Saarthi AI V8
agent/agent_core.py

Core agent engine with tool execution support.
"""

from .planner import Planner
from .executor import Executor
from .tool_registry import ToolRegistry
from core.logger import logger


class AgentCore:
    def __init__(self):
        self.planner = Planner()
        self.registry = ToolRegistry()
        self.executor = Executor(self.registry)

    # =========================
    # REGISTER TOOL
    # =========================

    def register_tool(self, name, func):
        self.registry.register(name, func)

    # =========================
    # RUN AGENT
    # =========================

    def run(self, user_input):
        try:
            logger.info("Agent running")

            plan = self.planner.create_plan(user_input)

            result = self.executor.execute(
                plan,
                {"input": user_input}
            )

            return result

        except Exception as e:
            logger.error(f"Agent error: {e}")
            return f"Agent failed: {e}"