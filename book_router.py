from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from book_schema import BookCreate, BookUpdate, BookResponse
import book_service

router = APIRouter(
    prefix="/api/v1/books",
    tags=["Books Management"]
)


@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return book_service.create_book(db, book)


@router.get("/search", response_model=List[BookResponse])
def search_books(query: str = Query(...), db: Session = Depends(get_db)):
    return book_service.search_books(db, query)


@router.get("/borrow-warning", response_model=List[BookResponse])
def borrow_warning(threshold: int = 5, db: Session = Depends(get_db)):
    return book_service.get_borrow_warning(db, threshold)


@router.get("/top-borrowed", response_model=List[BookResponse])
def top_borrowed(limit: int = 5, db: Session = Depends(get_db)):
    return book_service.get_top_borrowed(db, limit)


@router.get("", response_model=List[BookResponse])
def get_all_books(db: Session = Depends(get_db)):
    return book_service.get_all_books(db)


@router.get("/{id}", response_model=BookResponse)
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    book = book_service.get_book_by_id(db, id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy sách có ID: {id}"
        )
    return book


@router.put("/{id}", response_model=BookResponse)
def update_book(id: int, book_data: BookUpdate, db: Session = Depends(get_db)):
    updated_book = book_service.update_book(db, id, book_data)
    if not updated_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy sách có ID: {id}"
        )
    return updated_book


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(id: int, db: Session = Depends(get_db)):
    success = book_service.delete_book(db, id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy sách có ID: {id}"
        )
    return None
