import yfinance as yf
from fastapi import HTTPException
from app.schemas.market import StockQuoteResponse
from app.services.indicators import calculate_ema, calculate_rsi


def get_stock_analysis(ticker: str) -> StockQuoteResponse:
    formatted_ticker = ticker.upper()
    if not formatted_ticker.endswith((".NS", ".BO")) and not formatted_ticker.startswith("^"):
        formatted_ticker = f"{formatted_ticker}.NS"

    df = yf.download(formatted_ticker, period="3mo", interval="1d", progress=False)

    if df.empty or len(df) < 20:
        raise HTTPException(status_code=404, detail=f"Insufficient market data found for {formatted_ticker}")

    close_prices = df["Close"].squeeze()

    latest_close = round(float(close_prices.iloc[-1]), 2)
    previous_close = round(float(close_prices.iloc[-2]), 2)
    change_percent = round(((latest_close - previous_close) / previous_close) * 100, 2)

    return StockQuoteResponse(
        symbol=formatted_ticker,
        latest_close=latest_close,
        previous_close=previous_close,
        change_percent=change_percent,
        rsi_14=calculate_rsi(close_prices, period=14),
        ema_20=calculate_ema(close_prices, span=20),
    )