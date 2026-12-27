from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AI Resume & Job Matching API"
    jwt_secret: str = "change-this-secret-in-production"
    jwt_algorithm: str = "HS256"
    postgres_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/resume_ai"
    mongo_url: str = "mongodb://localhost:27017"
    mongo_db: str = "resume_ai"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
