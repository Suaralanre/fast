from datetime import datetime, timezone
from typing import Annotated

from fastapi import FastAPI, Depends, HTTPException, status, Body
from dbconn import get_db
from models import Book
from utils import create_book
from sqlalchemy.orm import Session
from schemas import BookSchema, BookCreate, BookUpdate
from sqlalchemy import select
from uuid import UUID
from tags import Tags
from fastapi.security import OAuth2PasswordBearer

app = FastAPI(debug=True)

# Just the Database Type
Database = Annotated[Session, Depends(get_db)]


@app.post(
    "/book/add",
    status_code=status.HTTP_201_CREATED,
    response_model=BookSchema,
    description="Add a book",
    tags=[Tags.book],
)
async def add_book(book: BookCreate, db: Database):
    return await create_book(db, book)


@app.get(
    "/book/list",
    response_model=list[BookSchema],
    description="return all books",
    tags=[Tags.book],
)
async def list_books(db: Database):
    stmt = select(Book)
    return db.scalars(stmt).all()


# noinspection PyTypeChecker
@app.get(
    "/book/{book_id}",
    response_model=BookSchema,
    description="Get a single book with its id",
    tags=[Tags.book],
)
async def get_book(book_id: UUID, db: Database):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalar(stmt)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )
    return book


@app.patch(
    "/book/{book_id}",
    response_model=BookSchema,
    description="Partial Update of a book",
    tags=[Tags.book],
)
async def update_book(book_id: UUID, item: BookUpdate, db: Database):
    stored_book = db.scalar(select(Book).where(Book.id == book_id))
    if stored_book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Try getting that book again",
        )
    update_data = item.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(stored_book, field, value)

    stored_book.updated_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(stored_book)

    return stored_book


@app.put(
    "/book/{book_id}",
    response_model=BookSchema,
    tags=[Tags.book],
    description="Full Update of a book",
)
async def replace_book(book_id: UUID, item: BookCreate, db: Database):
    stored_book = db.scalar(select(Book).where(Book.id == book_id))
    if stored_book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    # Complete replacement - update all fields
    for field in item.model_dump().keys():
        setattr(stored_book, field, getattr(item, field))

    stored_book.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(stored_book)
    return stored_book


@app.delete(
    "/book/{book_id}",
    tags=[Tags.book],
    description="Delete a book",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_book(book_id: UUID, db: Database):
    stored_book = db.scalar(select(Book).where(Book.id == book_id))
    if stored_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(stored_book)
    db.commit()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/items")
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):
    return {"token": token}


# TODO:  Update the ERD diagram
# TODO: Create a database schema for users
# TODO: Delete old data
# TODO: Implement routing
# TODO: Authentication(login and Register) for new users
# TODO: Authorization
# TODO: Trial file uploading for new users
# TODO: Trial a verification endpoint for users that can only be changed by an admin
# TODO: Dockerize application as well as Docker compose (Read Django for professionals website)
# TODO: Start our project as well start learning Background tasks and Redis
