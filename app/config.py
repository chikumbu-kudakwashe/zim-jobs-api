import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./default.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"

    def __init__(self) -> None:
        # asyncpg needs the +asyncpg driver; hosts like Railway hand out plain postgresql:// URLs.
        url = self.DATABASE_URL
        if url.startswith("postgres://"):
            url = "postgresql://" + url[len("postgres://"):]
        if url.startswith("postgresql://"):
            url = "postgresql+asyncpg://" + url[len("postgresql://"):]
        self.DATABASE_URL = url
        if not self.SECRET_KEY:
            raise RuntimeError("SECRET_KEY environment variable is required")


settings = Settings()
