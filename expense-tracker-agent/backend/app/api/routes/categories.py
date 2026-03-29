from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import Category, User
from app.schemas.category import CategoryCreate


router = APIRouter()


@router.get("")
def list_categories(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    categories = db.query(Category).filter((Category.user_id == user.id) | (Category.is_system.is_(True))).order_by(Category.name.asc()).all()
    return [{"id": str(category.id), "name": category.name, "color": category.color, "icon": category.icon, "is_system": category.is_system} for category in categories]


@router.post("")
def create_category(payload: CategoryCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    category = Category(user_id=user.id, name=payload.name, color=payload.color, icon=payload.icon, is_system=False)
    db.add(category)
    db.commit()
    db.refresh(category)
    return {"id": str(category.id), "name": category.name, "color": category.color, "icon": category.icon, "is_system": category.is_system}
