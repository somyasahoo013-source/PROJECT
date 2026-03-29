from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import Budget, Expense, User
from app.schemas.insights import DashboardResponse
from app.services.insights import build_dashboard


router = APIRouter()


@router.get("/dashboard", response_model=DashboardResponse)
def dashboard(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expenses = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.user_id == user.id).all()
    budgets = db.query(Budget).filter(Budget.user_id == user.id).all()
    return build_dashboard(expenses, budgets)
