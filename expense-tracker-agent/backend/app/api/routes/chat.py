from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import ChatMessage, Expense, User
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_agent import answer_finance_question


router = APIRouter()


@router.post("", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expenses = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.user_id == user.id).all()
    result = answer_finance_question(payload.message, expenses)
    db.add(ChatMessage(user_id=user.id, role="user", content=payload.message))
    db.add(ChatMessage(user_id=user.id, role="assistant", content=result["answer"], metadata_json=result["context"]))
    db.commit()
    return result
