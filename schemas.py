from pydantic import BaseModel, ConfigDict, Field, EmailStr
from datetime import datetime
from uuid import UUID
from typing import Annotated
from tags import ExpLevel


class BookSchema(BaseModel):
    id: UUID
    title: str
    author: UUID
    year: str
    isbn: Annotated[str, Field(max_length=10)]
    summary: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class BookCreate(BaseModel):
    title: str
    author: str
    year: str
    isbn: str
    summary: str

    model_config = ConfigDict(from_attributes=True)


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    year: str | None = None
    isbn: str | None = None
    summary: str | None = None

    model_config = ConfigDict(from_attributes=True)


class User(BaseModel):
    id: UUID
    username: str
    email: EmailStr
    experience: ExpLevel
    is_verified: bool
    is_admin: bool
    created_at: datetime
    updated_at: datetime


class UserCreate(User):
    password: str


class UserUpdate(BaseModel):
    password: str
    email: EmailStr
    is_verified: bool
    is_admin: bool
