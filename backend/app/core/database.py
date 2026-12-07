
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)

# Membuat URL koneksi PostgreSQL
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)

# Membuat engine database
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Membuat session database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base untuk model database
Base = declarative_base()


# Dependency untuk mendapatkan koneksi database
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
