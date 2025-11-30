"""Simple evaluator that checks plan -> notes -> quizzes consistency."""


def evaluate(outputs: dict, min_questions: int = 1) -> dict:
    plan = outputs.get("plan", {})
    sessions = plan.get("sessions", [])
    notes = {n["session_id"]: n for n in outputs.get("notes", [])}
    quizzes = {q["session_id"]: q for q in outputs.get("quizzes", [])}
    issues = []
    for s in sessions:
        sid = s.get("id")
        if sid not in notes:
            issues.append(f"Missing notes for session {sid}")
        qcount = len(quizzes.get(sid, {}).get("questions", []))
        if qcount < min_questions:
            issues.append(f"Too few questions for session {sid}: {qcount}")
    return {"ok": len(issues) == 0, "issues": issues}
