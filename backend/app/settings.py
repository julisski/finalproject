from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgres://vanessarodriguez@localhost:5432/flashcards"

    REDIS_URL: str = "redis://localhost"
    FRONTEND_ORIGIN: str = "http://localhost:3000"
    SESSION_COOKIE_NAME: str = "session"
    SESSION_TTL_SECONDS: int = 604800  # 7 days

    class Config:
        env_file = ".env"

settings = Settings()
