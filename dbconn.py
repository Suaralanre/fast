from sqlalchemy import create_engine
from sqlalchemy import URL
from sqlalchemy.orm import sessionmaker, declarative_base, DeclarativeBase
from config import settings

dbURL = URL.create(
    drivername=settings.DRIVERNAME,
    username=settings.DB_USERNAME,
    password=settings.PASSWORD,
    host=settings.HOST,
    port=settings.PORT,
    database=settings.DATABASE,
)

engine = create_engine(dbURL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
