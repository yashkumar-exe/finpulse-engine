from pydantic import BaseModel, Field


class StockQuoteResponse(BaseModel):
    symbol: str = Field(..., example="RELIANCE.NS")
    latest_close: float
    previous_close: float
    change_percent: float
    rsi_14: float
    ema_20: float