from pydantic import BaseModel


class CategoryCreate(BaseModel):
    name: str
    color: str = "#1d4ed8"
    icon: str = "wallet"


class CategoryRead(CategoryCreate):
    id: str
    is_system: bool
