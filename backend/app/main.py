
from fastapi import FastAPI, Depends

from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import get_db


app = FastAPI(
    title="DocuMind AI",
    description="AI-powered Document Intelligence Platform",
    version="1.0.0"
)


# ROOT ENDPOINT
@app.get("/")
def home():

    return {
        "message": "Welcome to DocuMind AI",
        "status": "Application is running"
    }


# APPLICATION HEALTH CHECK
@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# DATABASE HEALTH CHECK
@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "status": "healthy"
    }
