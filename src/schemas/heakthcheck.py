from pydantic import BaseModel


class HealthcheckSchema(BaseModel):
    id: int
    table_name: str
    update_exist: bool
    wb_api_exception: bool
    inner_method_exception: bool
    checked_at: str

    class Config:
        orm_mode=True