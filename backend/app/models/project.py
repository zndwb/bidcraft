from datetime import datetime
from typing import Any
from pydantic import BaseModel, Field


class Project(BaseModel):
    id: str
    project_name: str
    department: str
    raw_input_text: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    extraction_result: dict[str, Any] | None = None
