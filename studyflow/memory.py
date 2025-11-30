"""Simple JSON-backed session store for StudyFlow."""

import json
from pathlib import Path
from typing import Dict

STORE = Path("data") / "sessions.json"
STORE.parent.mkdir(parents=True, exist_ok=True)
if not STORE.exists():
    STORE.write_text("{}", encoding="utf-8")


def _read() -> Dict:
    return json.loads(STORE.read_text(encoding="utf-8"))


def _write(data: Dict):
    STORE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def get_session_state(user_id: str) -> Dict:
    data = _read()
    return data.get(str(user_id), {})


def update_session_state(user_id: str, update: Dict) -> Dict:
    data = _read()
    data.setdefault(str(user_id), {})
    data[str(user_id)].update(update)
    _write(data)
    return data[str(user_id)]


def list_sessions():
    return list(_read().keys())
