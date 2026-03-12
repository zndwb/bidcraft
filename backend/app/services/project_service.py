from uuid import uuid4

from app.models.project import Project
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import CreateProjectRequest


class ProjectService:
    def __init__(self, repository: ProjectRepository) -> None:
        self.repository = repository

    def create_project(self, request: CreateProjectRequest) -> Project:
        project = Project(
            id=str(uuid4()),
            project_name=request.project_name,
            department=request.department,
            raw_input_text=request.raw_input_text,
        )
        return self.repository.save(project)

    def get_project(self, project_id: str) -> Project | None:
        return self.repository.get(project_id)

    def save_project(self, project: Project) -> Project:
        return self.repository.save(project)
