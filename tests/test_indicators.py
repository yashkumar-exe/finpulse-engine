import pandas as pd
from app.services.indicators import calculate_ema, calculate_rsi


def test_calculate_ema_constant_series():
    # If price never changes, EMA must equal that exact price
    prices = pd.Series([100.0] * 25)
    assert calculate_ema(prices, span=20) == 100.0


def test_calculate_ema_uptrend():
    prices = pd.Series([float(i) for i in range(1, 30)])
    ema = calculate_ema(prices, span=20)
    # EMA lags behind the latest price (29.0) in a steady uptrend
    assert 18.0 < ema < 29.0


def test_calculate_rsi_strong_uptrend():
    # Strictly increasing prices should push RSI close to 100
    prices = pd.Series([100.0 + i * 2 for i in range(20)])
    rsi = calculate_rsi(prices, period=14)
    assert rsi > 95.0


def test_calculate_rsi_strong_downtrend():
    # Strictly decreasing prices should push RSI close to 0
    prices = pd.Series([200.0 - i * 2 for i in range(20)])
    rsi = calculate_rsi(prices, period=14)
    assert rsi < 5.0