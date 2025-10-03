from schemas import BookCreate
from models import Book
from sqlalchemy.orm import Session


async def create_book(db: Session, book: BookCreate):
    data = Book(**book.model_dump())
    db.add(data)
    db.commit()
    db.refresh(data)
    return data
