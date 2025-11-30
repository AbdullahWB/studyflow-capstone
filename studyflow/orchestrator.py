"""Top-level orchestrator that composes agents into a study workflow."""

from .agents.planner import PlannerAgent
from .agents.noter import NoterAgent
from .agents.quizzer import QuizAgent
from .agents.progress import ProgressAgent
from .tools import save_json


class StudyOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.noter = NoterAgent()
        self.quizzer = QuizAgent()
        self.progress = ProgressAgent()

    def run(
        self,
        user_id: str,
        user_goal: str,
        resources_path: str,
        weekly_time_minutes: int = 300,
    ):
        plan = self.planner.run(user_goal, resources_path, weekly_time_minutes)
        outputs = {"plan": plan, "notes": [], "quizzes": []}
        # For demo runs we limit to first 3 sessions to keep runtime small
        for session in plan.get("sessions", [])[:3]:
            notes = self.noter.run(session, resources_path)
            quiz = self.quizzer.run(notes)
            outputs["notes"].append(notes)
            outputs["quizzes"].append(quiz)
            self.progress.run(user_id, session.get("id"))
        save_path = save_json(outputs, f"studyflow_{user_id}.json")
        outputs["save_path"] = save_path
        return outputs


root_agent = StudyOrchestrator()
