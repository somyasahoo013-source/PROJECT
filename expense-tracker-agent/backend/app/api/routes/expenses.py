from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import Response
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import CategorizationFeedback, Category, Expense, User
from app.schemas.expense import ExpenseCreate, ExpenseRead, ExpenseUpdate, ReceiptParseResponse
from app.services.categorizer import categorize_expense
from app.services.exporter import export_expenses_to_excel, export_summary_to_pdf
from app.services.ocr import extract_text_from_upload, parse_receipt_text


router = APIRouter()


def serialize_expense(expense: Expense) -> dict:
    return {
        "id": expense.id,
        "merchant": expense.merchant,
        "amount": float(expense.amount),
        "expense_date": expense.expense_date,
        "note": expense.note,
        "payment_method": expense.payment_method,
        "source": expense.source,
        "tags": expense.tags or [],
        "category": {"id": str(expense.category.id), "name": expense.category.name, "color": expense.category.color} if expense.category else None,
    }


@router.get("", response_model=list[ExpenseRead])
def list_expenses(
    start_date: date | None = None,
    end_date: date | None = None,
    category_id: UUID | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    query = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.user_id == user.id)
    if start_date:
        query = query.filter(Expense.expense_date >= start_date)
    if end_date:
        query = query.filter(Expense.expense_date <= end_date)
    if category_id:
        query = query.filter(Expense.category_id == category_id)
    expenses = query.order_by(Expense.expense_date.desc()).all()
    return [serialize_expense(expense) for expense in expenses]


@router.post("", response_model=ExpenseRead)
def create_expense(payload: ExpenseCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    category_id = payload.category_id
    if not category_id:
        user_feedback = [
            item.selected_category
            for item in db.query(CategorizationFeedback)
            .filter(CategorizationFeedback.user_id == user.id, CategorizationFeedback.merchant.ilike(f"%{payload.merchant}%"))
            .all()
        ]
        category_name, confidence = categorize_expense(payload.merchant, payload.note, user_feedback)
        category = db.query(Category).filter((Category.user_id == user.id) | (Category.is_system.is_(True)), Category.name == category_name).first()
        category_id = category.id if category else None
    else:
        _, confidence = categorize_expense(payload.merchant, payload.note)

    expense = Expense(
        user_id=user.id,
        category_id=category_id,
        merchant=payload.merchant,
        note=payload.note,
        amount=payload.amount,
        expense_date=payload.expense_date,
        payment_method=payload.payment_method,
        source=payload.source,
        tags=payload.tags,
        ai_confidence=confidence,
    )
    db.add(expense)
    db.commit()
    db.refresh(expense)
    stored = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.id == expense.id).first()
    return serialize_expense(stored)


@router.post("/{expense_id}/correct-category")
def correct_category(expense_id: UUID, category_id: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expense = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.id == expense_id, Expense.user_id == user.id).first()
    category = db.query(Category).filter(Category.id == category_id).first()
    if not expense or not category:
        raise HTTPException(status_code=404, detail="Expense or category not found")

    expense.category_id = category.id
    db.add(CategorizationFeedback(user_id=user.id, merchant=expense.merchant, note=expense.note, selected_category=category.name))
    db.commit()
    db.refresh(expense)
    stored = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.id == expense.id).first()
    return serialize_expense(stored)


@router.patch("/{expense_id}", response_model=ExpenseRead)
def update_expense(expense_id: UUID, payload: ExpenseUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expense = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == user.id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(expense, field, value)
    db.commit()
    db.refresh(expense)
    stored = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.id == expense.id).first()
    return serialize_expense(stored)


@router.delete("/{expense_id}")
def delete_expense(expense_id: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expense = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == user.id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    db.delete(expense)
    db.commit()
    return {"deleted": True}


@router.post("/parse-receipt", response_model=ReceiptParseResponse)
async def parse_receipt(file: UploadFile = File(...), user: User = Depends(get_current_user)):
    content = await file.read()
    raw_text = extract_text_from_upload(file.filename, content)
    return parse_receipt_text(raw_text)


@router.get("/export/excel")
def export_excel(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expenses = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.user_id == user.id).all()
    content = export_expenses_to_excel(expenses)
    return Response(content=content, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=expenses.xlsx"})


@router.get("/export/pdf")
def export_pdf(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    expenses = db.query(Expense).options(joinedload(Expense.category)).filter(Expense.user_id == user.id).all()
    content = export_summary_to_pdf(expenses)
    return Response(content=content, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=expense-report.pdf"})
