"""Technical indicators for feature engineering."""

import pandas as pd


def calculate_sma(prices: pd.Series, window: int) -> pd.Series:
    """Calculate Simple Moving Average."""
    return prices.rolling(window=window).mean()


def calculate_ema(prices: pd.Series, window: int) -> pd.Series:
    """Calculate Exponential Moving Average."""
    return prices.ewm(span=window, adjust=False).mean()


def calculate_rsi(prices: pd.Series, window: int = 14) -> pd.Series:
    """Calculate Relative Strength Index."""
    delta = prices.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi


def calculate_macd(
    prices: pd.Series,
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """Calculate MACD, signal line, and histogram."""
    ema_fast = calculate_ema(prices, fast)
    ema_slow = calculate_ema(prices, slow)
    macd = ema_fast - ema_slow
    signal_line = calculate_ema(macd, signal)
    histogram = macd - signal_line
    return macd, signal_line, histogram


def calculate_bollinger_bands(
    prices: pd.Series,
    window: int = 20,
    num_std: float = 2.0,
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """Calculate Bollinger Bands."""
    sma = calculate_sma(prices, window)
    std = prices.rolling(window=window).std()
    upper = sma + (std * num_std)
    lower = sma - (std * num_std)
    return upper, sma, lower


def calculate_volatility(prices: pd.Series, window: int = 20) -> pd.Series:
    """Calculate rolling volatility (standard deviation)."""
    return prices.pct_change().rolling(window=window).std()


def calculate_momentum(prices: pd.Series, window: int = 10) -> pd.Series:
    """Calculate momentum (rate of change)."""
    return prices.pct_change(periods=window)


def calculate_atr(high: pd.Series, low: pd.Series, close: pd.Series, window: int = 14) -> pd.Series:
    """Calculate Average True Range."""
    tr1 = high - low
    tr2 = (high - close.shift(1)).abs()
    tr3 = (low - close.shift(1)).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    return tr.rolling(window=window).mean()


def add_all_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Add all technical indicators to a DataFrame."""
    result = df.copy()
    result["sma_20"] = calculate_sma(df["close"], 20)
    result["sma_50"] = calculate_sma(df["close"], 50)
    result["sma_200"] = calculate_sma(df["close"], 200)
    result["ema_12"] = calculate_ema(df["close"], 12)
    result["ema_26"] = calculate_ema(df["close"], 26)
    result["rsi_14"] = calculate_rsi(df["close"], 14)
    result["macd"], result["macd_signal"], result["macd_hist"] = calculate_macd(df["close"])
    result["bb_upper"], result["bb_middle"], result["bb_lower"] = calculate_bollinger_bands(
        df["close"]
    )
    result["volatility_20"] = calculate_volatility(df["close"], 20)
    result["momentum_10"] = calculate_momentum(df["close"], 10)
    result["atr_14"] = calculate_atr(df["high"], df["low"], df["close"], 14)
    result["volume_sma_20"] = df["volume"].rolling(20).mean()
    result = result.dropna()
    return result
