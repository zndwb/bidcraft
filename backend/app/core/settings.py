from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "BidCraft AI Sprint 1"
    app_version: str = "0.1.0-sprint1"
    environment: str = "local"

    deepseek_api_key: str = Field(default="")
    deepseek_base_url: str = Field(default="https://api.deepseek.com")
    deepseek_model: str = Field(default="deepseek-chat")
    request_timeout_seconds: int = Field(default=30)

    runtime_dir: str = Field(default=str(Path(__file__).resolve().parents[3] / "data" / "runtime"))
    extraction_schema_path: str = Field(default=str(Path(__file__).resolve().parents[3] / "data" / "schemas" / "extraction.schema.json"))

    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[3] / ".env"),
        extra="ignore"
    )


settings = Settings()
