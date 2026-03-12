from functools import lru_cache

from app.core.settings import settings
from app.repositories.project_repository import ProjectRepository
from app.services.extraction_service import ExtractionService
from app.services.project_service import ProjectService


@lru_cache
def get_project_repository() -> ProjectRepository:
    return ProjectRepository(runtime_dir=settings.runtime_dir)


@lru_cache
def get_project_service() -> ProjectService:
    return ProjectService(repository=get_project_repository())


@lru_cache
def get_extraction_service() -> ExtractionService:
    return ExtractionService(schema_path=settings.extraction_schema_path)
