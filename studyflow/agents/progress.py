"""ProgressAgent: update and retrieve simple progress state."""

from ..memory import get_session_state, update_session_state


class ProgressAgent:
    def __init__(self, model=None):
        self.model = model

    def run(self, user_id: str, session_id: int, status: str = "completed") -> dict:
        state = get_session_state(user_id)
        completed = state.get("completed_sessions", [])
        if session_id not in completed:
            completed.append(session_id)
        update = {"completed_sessions": completed}
        update_session_state(user_id, update)
        return update
