from sqlalchemy.orm import Session
from sqlalchemy import or_
from book_model import BookModel
from book_schema import BookCreate, BookUpdate


def create_book(db: Session, book_data: BookCreate):
    new_book = BookModel(**book_data.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def get_all_books(db: Session):
    return db.query(BookModel).all()


def get_book_by_id(db: Session, book_id: int):
    return db.query(BookModel).filter(BookModel.id == book_id).first()


def update_book(db: Session, book_id: int, book_data: BookUpdate):
    db_book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not db_book:
        return None

    update_data = book_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book(db: Session, book_id: int):
    db_book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not db_book:
        return False

    db.delete(db_book)
    db.commit()
    return True


def search_books(db: Session, query: str):
    search_pattern = f"%{query}%"
    return db.query(BookModel).filter(
        or_(
            BookModel.title.ilike(search_pattern),
            BookModel.author.ilike(search_pattern),
            BookModel.category.ilike(search_pattern)
        )
    ).all()


def get_borrow_warning(db: Session, threshold: int):
    return db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()


def get_top_borrowed(db: Session, limit: int):
    return db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()
