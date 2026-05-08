from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./joblens.db"
    INFOJOBS_CLIENT_ID: str = ""
    INFOJOBS_CLIENT_SECRET: str = ""
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    class Config:
        env_file = ".env"


settings = Settings()
