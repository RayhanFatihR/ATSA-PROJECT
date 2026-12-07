
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import get_db

app = FastAPI(
    title="ATSA Backend API",
    description="AI Trash Sorting Assistant API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to ATSA Backend API",
        "status": "running"
    }


@app.get("/api/v1/health")
def health():
    return {
        "status": "ok",
        "message": "ATSA Backend is running"
    }


# Mengecek koneksi PostgreSQL
@app.get("/api/v1/db-health")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": "atsa_db",
            "message": "PostgreSQL connection successful"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail={
                "code": "DATABASE_UNAVAILABLE",
                "message": "Database connection failed"
            }
        )
