from dataclasses import dataclass
import os


@dataclass
class StudyflowConfig:
    worker_model: str = os.getenv("WORKER_MODEL", "local-mock")
    critic_model: str = os.getenv("CRITIC_MODEL", "local-mock")
    project_name: str = os.getenv("PROJECT_NAME", "studyflow-capstone")
    data_dir: str = os.getenv("DATA_DIR", "data")


config = StudyflowConfig()
