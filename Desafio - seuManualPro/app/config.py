import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

class Settings:
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{BASE_DIR / 'db.sqlite3'}"
    )
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"

settings = Settings()