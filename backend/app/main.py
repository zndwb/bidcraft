from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.projects import router as projects_router
from app.core.settings import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="BidCraft AI Sprint 1 backend. Current scope: project creation + structured extraction.",
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "project": "BidCraft AI",
        "stage": "Sprint 1",
        "message": "Current repo snapshot only covers project scaffold and structured extraction.",
    }


app.include_router(health_router)
app.include_router(projects_router)
