from fastapi import FastAPI
from app.api.v1.market import router as market_router

app = FastAPI(
    title="FinPulse Engine",
    description="Async Indian Market Quantitative Screener & Research API",
    version="0.1.0",
)

app.include_router(market_router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {"status": "ok"}