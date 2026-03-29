from pydantic import BaseModel


class InsightCard(BaseModel):
    title: str
    value: str
    delta: str
    tone: str


class DashboardResponse(BaseModel):
    summary: dict
    cards: list[InsightCard]
    category_breakdown: list[dict]
    daily_trend: list[dict]
    budget_status: list[dict]
    anomalies: list[dict]
    forecast: list[dict]
    recurring: list[dict]
