from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP

from src.dependencies.database import HealthcheckBase, OuterBase


class HealthcheckResult(HealthcheckBase):
    __tablename__ = 'healthcheck_results'

    id = Column(Integer, primary_key=True)
    table_name = Column(String)
    update_exist = Column(Boolean)
    marketplace_api_exception = Column(Boolean)
    inner_methods_exception = Column(Boolean)
    checked_at = Column(TIMESTAMP(timezone=True), default=datetime.now(timezone.utc))


class Sales(OuterBase):
    __tablename__ = 'sales'

    id = Column(Integer, primary_key=True)
    amount = Column(Integer)
    crated_at = Column(TIMESTAMP(timezone=True), default=datetime.now(timezone.utc))


class Stocks(OuterBase):
    __tablename__ = 'stocks'

    id = Column(Integer, primary_key=True)
    sku = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), default=datetime.now(timezone.utc))


class Returns(OuterBase):
    __tablename__ = 'returns'

    id = Column(Integer, primary_key=True)
    reason = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), default=datetime.now(timezone.utc))