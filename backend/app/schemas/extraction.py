from typing import Any
from pydantic import BaseModel, Field


class ExtractionResponse(BaseModel):
    project_id: str
    extracted_fields: dict[str, Any]
    message: str = Field(default="Extraction finished")
