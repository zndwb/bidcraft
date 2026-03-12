from datetime import datetime
from typing import Any
from pydantic import BaseModel, Field


class CreateProjectRequest(BaseModel):
    project_name: str = Field(..., description="项目名称")
    department: str = Field(..., description="需求部门")
    raw_input_text: str = Field(..., description="采购需求原文")


class ProjectResponse(BaseModel):
    id: str
    project_name: str
    department: str
    raw_input_text: str
    created_at: datetime
    extraction_result: dict[str, Any] | None = None
