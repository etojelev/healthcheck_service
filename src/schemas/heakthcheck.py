from pydantic import BaseModel
from datetime import date


class HealthcheckSchema(BaseModel):
    mp_api_exception: bool
    inner_method_exception: bool
    checked_at: str

class AcceptanceFbsActNewDate(BaseModel):
    date: date