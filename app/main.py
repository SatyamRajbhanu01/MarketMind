
from fastapi import FastAPI

app = FastAPI(
    title="MarketMind API",
    description=(
        "AI-powered market intelligence platform "
        "for financial research and decision support."
    ),
    version="0.1.0",
)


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
