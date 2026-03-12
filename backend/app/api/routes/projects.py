from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_extraction_service, get_project_service
from app.schemas.extraction import ExtractionResponse
from app.schemas.project import CreateProjectRequest, ProjectResponse
from app.services.extraction_service import ExtractionService
from app.services.project_service import ProjectService

router = APIRouter(prefix="/api/projects", tags=["Projects"])


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(
    request: CreateProjectRequest,
    project_service: ProjectService = Depends(get_project_service),
) -> ProjectResponse:
    project = project_service.create_project(request)
    return ProjectResponse(**project.model_dump())


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(
    project_id: str,
    project_service: ProjectService = Depends(get_project_service),
) -> ProjectResponse:
    project = project_service.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return ProjectResponse(**project.model_dump())


@router.post("/{project_id}/extract", response_model=ExtractionResponse)
def extract_project(
    project_id: str,
    project_service: ProjectService = Depends(get_project_service),
    extraction_service: ExtractionService = Depends(get_extraction_service),
) -> ExtractionResponse:
    project = project_service.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    extracted_fields = extraction_service.extract(
        project_name=project.project_name,
        department=project.department,
        raw_input_text=project.raw_input_text,
    )
    project.extraction_result = extracted_fields
    project_service.save_project(project)

    return ExtractionResponse(
        project_id=project.id,
        extracted_fields=extracted_fields,
        message="Sprint 1 extraction completed",
    )
