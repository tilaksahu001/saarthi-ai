"""
Saarthi AI V8
agent/executor.py

Executes plans step-by-step using registered tools.
"""

from core.logger import logger


class Executor:
    def __init__(self, registry):
        self.registry = registry

    # =========================
    # MAIN EXECUTION ENGINE
    # =========================

    def execute(self, plan, context):
        try:
            results = []

            # If plan is string → simple tool call or chat
            if isinstance(plan, str):
                return self._run_step(plan, context)

            # If plan is list → multi-step execution
            if isinstance(plan, list):
                for step in plan:
                    result = self._run_step(step, context)
                    results.append(result)

                return "\n".join(results)

            return "Invalid plan format"

        except Exception as e:
            logger.error(f"Executor error: {e}")
            return f"Execution failed: {e}"

    # =========================
    # SINGLE STEP RUNNER
    # =========================

    def _run_step(self, step, context):
        try:
            step = step.strip().lower()

            # Format: tool:name
            if step.startswith("tool:"):
                tool_name = step.replace("tool:", "").strip()

                tool = self.registry.get(tool_name)

                if not tool:
                    return f"Tool not found: {tool_name}"

                return tool(context)

            # Format: web search shortcut
            if "search" in step or "web" in step:
                tool = self.registry.get("web_search")

                if tool:
                    return tool(context)

            # Default fallback
            return step

        except Exception as e:
            logger.error(f"Step error: {e}")
            return f"Step failed: {e}"