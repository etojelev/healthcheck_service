import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.dependencies.database import healthcheck_db, outer_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with asyncio.TaskGroup() as tg:
        healthcheck_task = tg.create_task(healthcheck_db.init_pool())
        outer_task = tg.create_task(outer_db.init_pool())

    app.state.healthcheck_db = healthcheck_db
    app.state.outer_db = outer_db

    yield

    async with asyncio.TaskGroup() as tg:
        tg.create_task(app.state.healthcheck_db.close())
        tg.create_task(app.state.outer_db.close())

app = FastAPI(lifespan=lifespan)