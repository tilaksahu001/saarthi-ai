from core.agent import Agent
from core.logger import logger


class AutonomousAgent:

    def __init__(self):
        self.agent = Agent()

    def run_task(self, task: str):

        logger.info(f"AUTONOMOUS TASK: {task}")

        steps = self.plan(task)

        results = []

        for step in steps:
            result = self.agent.execute(step["action"], step["intent"])
            results.append(result)

        return self.summarize(results)

    # ---------------- PLANNER ----------------
    def plan(self, task: str):

        task = task.lower()

        steps = []

        if "study" in task:
            steps.append({"action": "search study material", "intent": "web"})
            steps.append({"action": "save notes", "intent": "memory"})

        elif "open app" in task:
            steps.append({"action": task, "intent": "system"})

        else:
            steps.append({"action": task, "intent": "web"})

        return steps

    # ---------------- SUMMARY ----------------
    def summarize(self, results):

        summary = "🤖 TASK COMPLETED:\n\n"

        for i, r in enumerate(results, 1):
            summary += f"{i}. {r}\n"

        return summary