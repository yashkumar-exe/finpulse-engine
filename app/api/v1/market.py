from fastapi import APIRouter
from app.schemas.market import StockQuoteResponse
from app.services.fetcher import get_stock_analysis

router = APIRouter(prefix="/market", tags=["Market Analytics"])


@router.get("/{ticker}", response_model=StockQuoteResponse)
def fetch_ticker_metrics(ticker: str):
    return get_stock_analysis(ticker)