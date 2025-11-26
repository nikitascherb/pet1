from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./burnout.db"
    SECRET_KEY: str = "super-secret-jwt-key-2025"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 1 неделя

    class Config:
        env_file = "../../.env"
        env_file_encoding = "utf-8"

settings = Settings()