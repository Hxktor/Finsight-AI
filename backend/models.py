from pydantic import BaseModel
from decimal import Decimal
from datetime import date
from typing import Literal


class Transaction(BaseModel):
    id: int
    merchant: str
    amount: Decimal
    category: str
    date: date
    type: Literal["income", "expense"]