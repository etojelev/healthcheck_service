import asyncio
import aiohttp
import time
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies.database import healtcheck_async_session_maker, outer_async_session_maker
from models import HealthcheckResult, Sales, Stocks, Returns
from config.settings import settings


TABLE_MODEL_MAP = {
    "sales": Sales,
    "stocks": Stocks,
    "returns": Returns,
}

async def call_api(
        session: aiohttp.ClientSession,
        url: str
):
    try:
        async with session.get(url=url, timeout=settings.API_TIMEOUT_SEC) as response:
            return {
                "url": url,
                "status": response.status,
                "body": (await response.text())[:2000]
            }
        
    except asyncio.TimeoutError:
        return{
            "url": url,
            "status": "timeout",
            "body": None
        }
    
    except Exception as error:
        return {
            "url": url,
            "status": "error",
            "body": str(error)
        }


async def check_table(table_name: str):
    start - time.time()
    details = {}


    model = TABLE_MODEL_MAP.get(table_name)

    if not model:
        raise ValueError(f"Table {table_name} not found")
    
    min_count = settings.TABLE_MIN_COUNT.get(table_name, 1)

    # проверка данных в OuterDB
    try:
        async with outer_async_session_maker() as outer_db_session:
            query = (select(func.count(model.id)).where(func.date(model.created_at) == func.current_date()))
            result = await outer_db_session.execute(query)
            count = result.scalar()
            update_exist = count >= min_count
    
    except Exception as error:
         # ошибка запроса в БД -> внутренняя проблема
        latency_ms = int((time.time() - start) * 1000)
        async with healtcheck_async_session_maker() as hs_session:
            healthcheck = HealthcheckResult(
                table_name=table_name,
                update_exist = False,
                marketplace_api_exception=False,
                inner_methods_exception = True
            )
        
        hs_session.add(healthcheck)
        await hs_session.commit()
        