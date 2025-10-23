from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import AnyUrl, Field
from typing import Optional


class Settings(BaseSettings):
    app_name: str = "Healthcare Appointment Tracker"
    environment: str = Field(default="development")
    secret_key: str = Field(default="dev-secret-change-me")
    access_token_expire_minutes: int = 60 * 24

    # Database
    sql_alchemy_database_uri: str = Field(
        default="sqlite:///./dev.db"
    )

    # CORS
    backend_cors_origins: list[str] = Field(default_factory=lambda: ["*"])

    # Celery / Redis
    redis_url: str = Field(default="redis://redis:6379/0")
    celery_broker_url: str = Field(default="redis://redis:6379/1")
    celery_result_backend: str = Field(default="redis://redis:6379/2")

    # EHR
    ehr_base_url: Optional[AnyUrl] = None
    ehr_api_key: Optional[str] = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="",
        extra="ignore",
    )


settings = Settings()  # type: ignore
