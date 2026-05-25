import os
import sys
from datetime import datetime
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """ Конфигурации сервиса """

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    current_year: int = int(os.getenv("CURRENT_YEAR", datetime.today().year))
    secret_key: str = os.getenv("SECRET_KEY", "")

    database_url: str = ""
    previous_database_url: str = ""

    stats_token: str = os.getenv("STATS_TOKEN", None)

    origins: list = [
        origin.strip()
        for origin in os.getenv("ALLOWED_HOSTS", "").split(",")
        if origin.strip()
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.database_url, self.previous_database_url = self._process_database_paths()

    def _normalize_database_path(self, path: str) -> str:
        """ Нормализация пути базы данных """
        normalized_path = path.replace("pgsql://", "postgresql://")
        normalized_path = normalized_path.replace("postgresql://", "postgresql+asyncpg://")
        return normalized_path

    def _process_database_paths(self):
        # Обработка текущей БД
        current_database_year = f"DATABASE_URL_{self.current_year}"
        current_database_url = os.getenv(current_database_year)

        if not current_database_url:
            print(f"{current_database_year} is not set in .env!")
            sys.exit(1)

        # Нормализация драйвера
        current_database_url = self._normalize_database_path(path=current_database_url)

        # Обработка прошлогодней БД
        previous_database_url = os.getenv(f"DATABASE_URL_{self.current_year - 1}")

        if not previous_database_url:
            print(f"{previous_database_url} is not set in .env!")
            sys.exit(1)

        previous_database_url = self._normalize_database_path(path=previous_database_url)

        return current_database_url, previous_database_url

    if not stats_token:
        print("STATS_TOKEN is not set in .env!")
        sys.exit(1)
