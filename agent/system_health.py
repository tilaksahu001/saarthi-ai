"""
Saarthi AI V8
core/system_health.py

Checks system stability, modules, and dependencies.
Prevents runtime crashes.
"""

from core.logger import logger


class SystemHealth:
    def __init__(self):
        self.status = {}

    # =========================
    # RUN FULL CHECK
    # =========================

    def run_checks(self):
        logger.info("Running system health check...")

        self.status["brain"] = self._check_module("brain")
        self.status["memory"] = self._check_module("core.memory_manager")
        self.status["conversation"] = self._check_module("core.conversation_manager")
        self.status["planner"] = self._check_module("agent.planner")
        self.status["executor"] = self._check_module("agent.executor")
        self.status["tools"] = self._check_module("tools.tool_registry")

        return self.status

    # =========================
    # MODULE CHECK
    # =========================

    def _check_module(self, module_name):
        try:
            __import__(module_name)
            logger.info(f"OK: {module_name}")
            return "OK"
        except Exception as e:
            logger.error(f"FAIL: {module_name} -> {e}")
            return f"FAIL: {e}"

    # =========================
    # SYSTEM STATUS REPORT
    # =========================

    def report(self):
        return {
            "system_status": self.status,
            "healthy": all(v == "OK" for v in self.status.values())
        }


# Singleton
system_health = SystemHealth()