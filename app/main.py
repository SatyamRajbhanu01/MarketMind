
from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.api.v1.companies import router as companies_router
from app.core.dependencies import get_db

app = FastAPI(
    title="MarketMind API",
    description=(
        "AI-powered market intelligence platform "
        "for financial research and decision support."
    ),
    version="0.1.0",
)

app.include_router(companies_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "name": "MarketMind",
        "version": "0.1.0",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "marketmind-api",
    }


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected",
    }
