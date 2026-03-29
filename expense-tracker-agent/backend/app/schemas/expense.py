from datetime import date
from uuid import UUID

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    merchant: str
    amount: float = Field(gt=0)
    expense_date: date
    category_id: UUID | None = None
    note: str | None = None
    payment_method: str | None = None
    tags: list[str] = []
    source: str = "manual"


class ExpenseUpdate(BaseModel):
    merchant: str | None = None
    amount: float | None = None
    expense_date: date | None = None
    category_id: UUID | None = None
    note: str | None = None
    payment_method: str | None = None
    tags: list[str] | None = None


class ExpenseRead(BaseModel):
    id: UUID
    merchant: str
    amount: float
    expense_date: date
    note: str | None
    payment_method: str | None
    source: str
    tags: list[str]
    category: dict | None = None

    class Config:
        from_attributes = True


class ReceiptParseResponse(BaseModel):
    merchant: str
    amount: float
    expense_date: date
    category_name: str
    confidence: float
    raw_text: str
