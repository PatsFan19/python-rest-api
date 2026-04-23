from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "FastAPI Starter"
    app_version: str = "1.0.0"
    debug: bool = False
    port: int = 8000

    class Config:
        env_file = ".env"


settings = Settings()
