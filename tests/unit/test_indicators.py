"""Test suite for technical indicators."""

import numpy as np
import pandas as pd
import pytest

from features.technical import (
    calculate_bollinger_bands,
    calculate_ema,
    calculate_macd,
    calculate_rsi,
    calculate_sma,
    calculate_volatility,
)


@pytest.fixture
def price_series():
    """Generate sample price series."""
    np.random.seed(42)
    return pd.Series(100 + np.cumsum(np.random.randn(50) * 2))


class TestIndicators:
    """Tests for technical indicators."""

    def test_calculate_sma(self, price_series):
        """Test SMA calculation."""
        sma = calculate_sma(price_series, window=10)

        assert len(sma) == len(price_series)
        assert sma.iloc[-1] == price_series.iloc[-10:].mean()

    def test_calculate_ema(self, price_series):
        """Test EMA calculation."""
        ema = calculate_ema(price_series, window=10)

        assert len(ema) == len(price_series)
        assert not ema.isna().all()

    def test_calculate_rsi(self, price_series):
        """Test RSI calculation."""
        rsi = calculate_rsi(price_series, window=14)

        assert len(rsi) == len(price_series)
        assert rsi.min() >= 0
        assert rsi.max() <= 100

    def test_calculate_macd(self, price_series):
        """Test MACD calculation."""
        macd, signal, hist = calculate_macd(price_series)

        assert len(macd) == len(price_series)
        assert len(signal) == len(price_series)
        assert len(hist) == len(price_series)

    def test_calculate_bollinger_bands(self, price_series):
        """Test Bollinger Bands calculation."""
        upper, middle, lower = calculate_bollinger_bands(price_series, window=20)

        assert len(upper) == len(price_series)
        valid = ~(upper.isna() | middle.isna() | lower.isna())
        assert (upper[valid] >= middle[valid]).all()
        assert (middle[valid] >= lower[valid]).all()

    def test_calculate_volatility(self, price_series):
        """Test volatility calculation."""
        vol = calculate_volatility(price_series, window=10)

        assert len(vol) == len(price_series)
        assert (vol.dropna() >= 0).all()
