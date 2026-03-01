"""Data collection module for market data ingestion."""

import logging

import pandas as pd
import yfinance as yf

logger = logging.getLogger(__name__)


class DataCollector:
    """Collects market data from various sources."""

    def __init__(self) -> None:
        self.cache: dict[str, pd.DataFrame] = {}

    def fetch_historical(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d",
    ) -> pd.DataFrame:
        """Fetch historical data for a symbol."""
        cache_key = f"{symbol}_{period}_{interval}"
        if cache_key in self.cache:
            logger.debug(f"Returning cached data for {symbol}")
            return self.cache[cache_key]

        logger.info(f"Fetching {period} data for {symbol}")
        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period, interval=interval)
            df = df.reset_index()
            df.columns = [c.lower().replace(" ", "_") for c in df.columns]
            self.cache[cache_key] = df
            return df
        except Exception as e:
            logger.error(f"Failed to fetch data for {symbol}: {e}")
            raise

    def fetch_realtime(self, symbol: str) -> pd.DataFrame:
        """Fetch real-time data for a symbol."""
        return self.fetch_historical(symbol, period="5d", interval="1m")

    def validate_data(self, df: pd.DataFrame) -> bool:
        """Validate data quality."""
        if df.empty:
            return False
        required_cols = {"open", "high", "low", "close", "volume"}
        return required_cols.issubset(df.columns)


collector = DataCollector()
