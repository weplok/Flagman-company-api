from pydantic import BaseModel
import os


class Settings(BaseModel):
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")
    app_name: str = "Flagman Company API"
    api_prefix: str = "/api/v1"


settings = Settings()
