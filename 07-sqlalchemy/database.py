from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from decouple import config

# SQlite3 database URL
# DATABASE_URL = "sqlite:///database.db"
DATABASE_URL = config("DATABASE_URL")


# Create a SQLAlchemy engine
engine = create_engine(
    url=DATABASE_URL
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

