"""PlannerAgent: builds a lightweight study plan from resources."""

from ..config import config
from ..tools import load_documents_tool
import math


class PlannerAgent:
    def __init__(self, model=None):
        self.model = model or config.worker_model

    def run(self, user_goal: str, resources_path: str, weekly_time_minutes: int = 300):
        # load documents (uses the tool shim)
        docs = load_documents_tool.run(resources_path)
        words = len(docs.split()) if docs else 0
        per_session = 1000
        n_sessions = max(1, math.ceil(words / per_session))
        n_sessions = min(n_sessions, 28)
        plan = {"title": f"Plan for: {user_goal}", "sessions": []}
        for i in range(n_sessions):
            plan["sessions"].append(
                {
                    "id": i + 1,
                    "title": f"Session {i+1}",
                    "topics": [f"Topic {(i % 5) + 1}"],
                    "estimated_time_minutes": min(
                        90, max(20, weekly_time_minutes // max(1, n_sessions))
                    ),
                }
            )
        return plan
