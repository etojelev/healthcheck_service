from pydantic_settings import BaseSettings, SettingsConfigDict


# class Settings(BaseSettings):
#     # маппер для проверки жизнедеятельности апи
#     TABLE_WB_MAP: dict[str, list[str]] = {
#         "sales": ["http://localhost:8001/wb/sales"],
#         "stocks": ["http://localhost:8001/wb/stocks"],
#         "orders": ["http://localhost:8001/wb/orders"]
#     }
#
#     TABLE_MIN_COUNT = {
#         "sales": 1,
#         "stocks": 1,
#         "returns": 1,
#     }
#
#     API_TIMEOUT_SEC: int = 10
#
#     app_address: str
#     app_port: int
#
#     healthcheck_postgres_user: str
#     healthcheck_postgres_password: str
#     healthcheck_postgres_db: str
#     healthcheck_postgres_host: str
#     healthcheck_postgres_port: int
#
#     outer_postgres_user: str
#     outer_postgres_password: str
#     outer_postgres_db: str
#     outer_postgres_host: str
#     outer_postgres_port: int
#
#     healthcheck_postgres_url: str
#     outer_postgres_url: str
#
#     model_config = SettingsConfigDict(
#         env_file='.env',
#         env_file_encoding='utf-8'
#     )

class Settings(BaseSettings):
    INNER_POSTGRES_USER: str
    INNER_POSTGRES_PASSWORD: str
    INNER_POSTGRES_DB: str
    INNER_POSTGRES_HOST: str
    INNER_POSTGRES_PORT: str

    OUTER_POSTGRES_USER: str
    OUTER_POSTGRES_PASSWORD: str
    OUTER_POSTGRES_DB: str
    OUTER_POSTGRES_HOST: str
    OUTER_POSTGRES_PORT: str

    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str
    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_DB: int
    REDIS_PASSWORD: str
    REDIS_TIMEOUT: float
    REDIS_MAX_CONNECTIONS: int

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
    )

settings = Settings()