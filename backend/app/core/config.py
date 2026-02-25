from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "Controle Financeiro Pessoal API"
    
    # DATABASE_URL pode vir do ambiente (Render/Supabase)
    DATABASE_URL: str = "sqlite:///./financas.db"
    
    def get_database_url(self) -> str:
        url = os.getenv("DATABASE_URL", self.DATABASE_URL)
        # O Supabase/Heroku às vezes manda postgres:// mas o SQLAlchemy exige postgresql://
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql://", 1)
        return url

    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    class Config:
        env_file = ".env"

settings = Settings()
