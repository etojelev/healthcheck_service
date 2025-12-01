from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.pool import AsyncAdaptedQueuePool

from src.config.settings import settings


healthcheck_db_engine = create_async_engine(
    url=settings.healthcheck_postgres_url,
    poolclass=AsyncAdaptedQueuePool,
    pool_size=20,
    max_overflow=10,
    pool_recycle=1800,
    pool_timeout=30
)

outer_db_engine = create_async_engine(
    url=settings.outer_postgres_url,
    poolclass=AsyncAdaptedQueuePool,
    pool_size=20,
    max_overflow=10,
    pool_recycle=1800,
    pool_timeout=30
)

healtcheck_async_session_maker = async_sessionmaker(healthcheck_db_engine, class_=AsyncSession)

outer_async_session_maker = async_sessionmaker(outer_db_engine, class_=AsyncSession)


class HealthcheckBase(DeclarativeBase):
    pass


class OuterBase(DeclarativeBase):
    pass


async def get_healthcheck_session() -> AsyncGenerator[AsyncSession, None]:
    async with healtcheck_async_session_maker as session:
        yield session

async def get_outer_session() ->AsyncGenerator[AsyncSession, None]:
    async with outer_async_session_maker as session:
        yield session