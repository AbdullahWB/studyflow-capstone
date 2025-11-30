import os
from pathlib import Path

from studyflow.orchestrator import root_agent


def test_run_demo(tmp_path):
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "a.txt").write_text(
        "This is a sample document. It covers topic A. It has details. More content to increase size."
    )
    outputs = root_agent.run(
        user_id="test",
        user_goal="Learn X",
        resources_path=str(docs_dir),
        weekly_time_minutes=300,
    )
    assert "plan" in outputs
    assert len(outputs.get("notes", [])) > 0
    assert len(outputs.get("quizzes", [])) > 0
