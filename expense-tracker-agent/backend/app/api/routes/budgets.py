from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import Budget, Expense, User
from app.schemas.budget import BudgetCreate, BudgetRead


router = APIRouter()


@router.get("", response_model=list[BudgetRead])
def list_budgets(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    budgets = db.query(Budget).filter(Budget.user_id == user.id).all()
    expenses = db.query(Expense).filter(Expense.user_id == user.id).all()
    response = []
    for budget in budgets:
        spent = sum(float(expense.amount) for expense in expenses if budget.category_id is None or budget.category_id == expense.category_id)
        usage_percent = round((spent / float(budget.amount_limit)) * 100, 2) if float(budget.amount_limit) else 0
        response.append({"id": budget.id, "name": budget.name, "amount_limit": float(budget.amount_limit), "category_id": budget.category_id, "period": budget.period, "alert_threshold": budget.alert_threshold, "spent": round(spent, 2), "usage_percent": usage_percent})
    return response


@router.post("", response_model=BudgetRead)
def create_budget(payload: BudgetCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    budget = Budget(user_id=user.id, **payload.model_dump())
    db.add(budget)
    db.commit()
    db.refresh(budget)
    return {"id": budget.id, "name": budget.name, "amount_limit": float(budget.amount_limit), "category_id": budget.category_id, "period": budget.period, "alert_threshold": budget.alert_threshold, "spent": 0, "usage_percent": 0}
