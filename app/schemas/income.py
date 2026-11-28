from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict


class IncomeCreate(BaseModel):
    description: str
    amount: Decimal
    is_fixed: bool
    received_date: date


class IncomeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    description: str
    amount: Decimal
    is_fixed: bool
    received_date: date
    user_id: int