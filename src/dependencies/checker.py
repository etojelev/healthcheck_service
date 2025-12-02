from fastapi import Depends, Request

from src.dependencies.database import HealthcheckDatabase, OuterDatabase


def get_healthcheck_db(request: Request) -> HealthcheckDatabase:
    return request.app.state.healthcheck_database

def get_outer_database(request: Request) -> OuterDatabase:
    return request.app.state.outer_database