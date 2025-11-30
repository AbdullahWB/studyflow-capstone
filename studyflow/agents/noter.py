"""NoterAgent: generate short notes for a session."""

from ..tools import load_documents_tool


class NoterAgent:
    def __init__(self, model=None):
        self.model = model

    def run(self, session: dict, resources_path: str) -> dict:
        docs = load_documents_tool.run(resources_path)
        excerpt = (docs[:1000] + "...") if docs else f"Notes for {session.get('title')}"
        return {
            "session_id": session.get("id"),
            "session_title": session.get("title"),
            "notes": excerpt,
            "key_concepts": session.get("topics", []),
        }
