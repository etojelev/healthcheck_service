from asyncpg import create_pool, Pool, Connection
from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator
from abc import ABC, abstractmethod

from src.config.settings import settings


class BasePoolManager(ABC):
    """Базовый слой абстракции для управления пулом соединений"""

    def __init__(self, min_size: int = 10, max_size: int = 20, **kwargs: Any):
        self._pool: Pool | None = None
        self._min_size = min_size
        self._max_size = max_size
        self._connection_kwargs: dict[str, Any] = kwargs

    @abstractmethod
    def get_dsn(self) -> str | None:
        raise NotImplementedError

    async def init_pool(self) -> None:
        if self._pool is not None:
            return
        dsn = self.get_dsn()
        self._pool = await create_pool(dsn=dsn, min_size=self._min_size, max_size=self._max_size, **self._connection_kwargs)

    async def close(self) -> None:
        if self._pool is not None:
            await self._pool.close()
            self._pool = None

    async def __aenter__(self):
        await self.init_pool()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()

    def _ensure_pool(self):
        if self._pool is None:
            raise RuntimeError("Pool not initialized")

    @asynccontextmanager
    async def acquire(self) -> AsyncGenerator[Connection, None]:
        self._ensure_pool()
        async with self._pool.acquire() as connection:
            yield connection

    @asynccontextmanager
    async def transaction(self):
        self._ensure_pool()
        async with self._pool.acquire() as conn:
            transaction = conn.transaction()
            await transaction.start()

            try:
                yield conn
            except Exception as error:
                await transaction.rollback()
                raise
            else:
                await transaction.commit()

    async def execute(self, query: str, *args):
        self._ensure_pool()
        async with self._pool.acquire() as connection:
            return connection.execute(query, *args)

    async def fetch(self, query: str, *args):
        self._ensure_pool()
        async with self._pool.acquire() as connection:
            return connection.fetch(query, *args)

    async def fetchrow(self, query: str, *args):
        self._ensure_pool()
        async with self._pool.acquire() as connection:
            return connection.fetchrow(query, *args)

    async def executemany(self, query: str, *args):
        self._ensure_pool()
        async with self._pool.acquire() as connection:
            return connection.fetchmany(query, *args)


class HealthcheckDatabase(BasePoolManager):
    def __init__(self, host: str, port: int, user: str, password: str, database: str, **kwargs: Any):
        super().__init__(**kwargs)
        self._host = host
        self._port = port
        self._user = user
        self._password = password
        self._database = database

    def get_dsn(self) -> str | None:
        return f"postgres://{self._user}:{self._password}@{self._host}:{self._port}/{self._database}"


class OuterDatabase(BasePoolManager):
    def __init__(self, host: str, port: int, user: str, password: str, database: str, **kwargs: Any):
        super().__init__(**kwargs)
        self._host = host
        self._port = port
        self._user = user
        self._password = password
        self._database = database

    def get_dsn(self) -> str | None:
        return f"postgres://{self._user}:{self._password}@{self._host}:{self._port}/{self._database}"

healthcheck_db = HealthcheckDatabase(
    host=settings.INNER_POSTGRES_HOST,
    port=settings.INNER_POSTGRES_PORT,
    user=settings.INNER_POSTGRES_USER,
    password=settings.INNER_POSTGRES_PASSWORD,
    database=settings.INNER_POSTGRES_DB
)

outer_db = OuterDatabase(
    host=settings.OUTER_POSTGRES_HOST,
    port=settings.OUTER_POSTGRES_PORT,
    user=settings.OUTER_POSTGRES_USER,
    password=settings.OUTER_POSTGRES_PASSWORD,
    database=settings.OUTER_POSTGRES_DB
)