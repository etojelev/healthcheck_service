from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # маппер для проверки жизнедеятельности апи
    TABLE_WB_MAP: dict(str, list(str)) = {
        "sales": ["http://localhost:8001/wb/sales"],
        "stocks": ["http://localhost:8001/wb/stocks"],
        "orders": ["http://localhost:8001/wb/orders"]
    }

    TABLE_MIN_COUNT = {
        "sales": 1,
        "stocks": 1,
        "returns": 1,
    }

    API_TIMEOUT_SEC: int = 10

    app_address: str
    app_port: int

    healthcheck_postgres_user: str
    healthcheck_postgres_password: str
    healthcheck_postgres_db: str
    healthcheck_postgres_host: str
    healthcheck_postgres_port: int

    outer_postgres_user: str
    outer_postgres_password: str
    outer_postgres_db: str
    outer_postgres_host: str
    outer_postgres_port: int

    healthcheck_postgres_url: str
    outer_postgres_url: str

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8'
    )

settings = Settings()