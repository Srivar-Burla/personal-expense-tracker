from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TransactionCreate(BaseModel):
    name: str
    amount: float
    category: str
    payment_medium: str
    payment_source: Optional[str] = None
    notes: Optional[str] = None

class TransactionResponse(BaseModel):
    id: int
    name: str
    amount: float
    datetime: datetime
    category: str
    payment_medium: str
    payment_source: Optional[str] = None
    notes: Optional[str] = None

    class Config:
        from_attributes = True