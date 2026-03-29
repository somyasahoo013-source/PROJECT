from uuid import UUID

from pydantic import BaseModel, Field


class BudgetCreate(BaseModel):
    name: str
    amount_limit: float = Field(gt=0)
    category_id: UUID | None = None
    period: str = "monthly"
    alert_threshold: int = 80


class BudgetRead(BudgetCreate):
    id: UUID
    spent: float = 0
    usage_percent: float = 0

    class Config:
        from_attributes = True
