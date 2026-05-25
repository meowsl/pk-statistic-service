from sqlalchemy.ext.asyncio import create_async_engine
from .settings import Settings

# Текущая БД
engine = create_async_engine(Settings().database_url)

# Прошлогдняя БД
engine_previous = create_async_engine(Settings().previous_database_url)
