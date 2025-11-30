"""Simple tools for StudyFlow.

This file provides local implementations for document loading and JSON
persistence. If Google ADK's FunctionTool exists it will try to wrap
the functions; otherwise a small local wrapper is provided so the
rest of the code can reference `load_documents_tool` and `save_json_tool`.
"""

import json
from pathlib import Path

BASE_DIR = Path("data")
BASE_DIR.mkdir(exist_ok=True)


def load_documents(path_str: str) -> str:
    """Read .txt files under a path and concatenate them.

    Accepts either a single file path or a directory.
    """
    path = Path(path_str)
    chunks = []
    if path.is_file():
        chunks.append(path.read_text(encoding="utf-8"))
    else:
        for p in path.rglob("*.txt"):
            try:
                chunks.append(p.read_text(encoding="utf-8"))
            except Exception:
                # skip unreadable files
                continue
    return "\n\n".join(chunks)


def save_json(output, filename: str) -> str:
    path = BASE_DIR / filename
    with path.open("w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    return str(path)


# Try to expose ADK-friendly objects but fall back to a tiny shim
try:
    from google.adk.tools import FunctionTool

    load_documents_tool = FunctionTool(load_documents)
    save_json_tool = FunctionTool(save_json)
except Exception:

    class FunctionToolMock:
        def __init__(self, func):
            self.func = func

        def run(self, *args, **kwargs):
            return self.func(*args, **kwargs)

    load_documents_tool = FunctionToolMock(load_documents)
    save_json_tool = FunctionToolMock(save_json)
