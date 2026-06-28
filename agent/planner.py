"""
Saarthi AI V8
agent/planner.py

Breaks user input into structured execution plan.
"""

from core.logger import logger


class Planner:
    def __init__(self):
        pass

    # =========================
    # CREATE PLAN
    # =========================

    def create_plan(self, user_input: str):
        try:
            text = user_input.lower()

            logger.info("Creating plan")

            plan = []

            # =========================
            # WEB RELATED TASK
            # =========================
            if any(k in text for k in [
                "latest", "news", "weather",
                "price", "update", "current"
            ]):
                plan.append("tool:web_search")

            # =========================
            # MEMORY TASK
            # =========================
            if any(k in text for k in [
                "my name", "remember",
                "my goal", "who am i",
                "my hobby"
            ]):
                plan.append("tool:memory")

            # =========================
            # COMPLEX TASK (MULTI STEP)
            # =========================
            if any(k in text for k in [
                "how to", "build", "create",
                "make", "learn", "plan"
            ]):
                plan.append("analysis:understand_task")
                plan.append("tool:web_search")
                plan.append("tool:memory")

            # =========================
            # DEFAULT CHAT
            # =========================
            if not plan:
                plan.append("tool:chat")

            # If only one item → return string
            if len(plan) == 1:
                return plan[0]

            return plan

        except Exception as e:
            logger.error(f"Planner error: {e}")
            return ["tool:chat"]