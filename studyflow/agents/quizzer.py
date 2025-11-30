"""QuizAgent: create simple quiz questions from notes."""


class QuizAgent:
    def __init__(self, model=None):
        self.model = model

    def run(self, notes: dict) -> dict:
        text = notes.get("notes", "")
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        questions = []
        for i, s in enumerate(sentences[:3]):
            questions.append(
                {
                    "id": i + 1,
                    "question": f"Briefly explain: {s[:80]}",
                    "choices": [],
                    "answer": None,
                }
            )
        return {"session_id": notes.get("session_id"), "questions": questions}
