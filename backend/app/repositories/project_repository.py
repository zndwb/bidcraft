from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.models.project import Project


class ProjectRepository:
    def __init__(self, runtime_dir: str) -> None:
        self.runtime_dir = Path(runtime_dir)
        self.projects_dir = self.runtime_dir / "projects"
        self.projects_dir.mkdir(parents=True, exist_ok=True)

    def save(self, project: Project) -> Project:
        path = self.projects_dir / f"{project.id}.json"
        path.write_text(project.model_dump_json(indent=2), encoding="utf-8")
        return project

    def get(self, project_id: str) -> Project | None:
        path = self.projects_dir / f"{project_id}.json"
        if not path.exists():
            return None
        data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        return Project(**data)
