from pydantic import BaseModel, Field
from typing import Optional


class BookCreate(BaseModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=100)
    category: str = Field(..., max_length=100)
    price: float = Field(..., gt=0)
    borrow_count: Optional[int] = Field(default=0, ge=0)
    available_quantity: Optional[int] = Field(default=0, ge=0)


class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    author: Optional[str] = Field(None, max_length=100)
    category: Optional[str] = Field(None, max_length=100)
    price: Optional[float] = Field(None, gt=0)
    borrow_count: Optional[int] = Field(None, ge=0)
    available_quantity: Optional[int] = Field(None, ge=0)


class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True
