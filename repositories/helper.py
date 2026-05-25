from functools import lru_cache
from pathlib import Path

from config import SQL_DIR


@lru_cache(maxsize=None)
def get_sql_query(filename: str) -> str:
    """ Парсинг SQL файла с запросом """
    file = Path(f"{SQL_DIR}/{filename}.sql")

    if not file.exists():
        raise ValueError(f"SQL файл не найден: {file}")

    return file.read_text(encoding="utf-8")
