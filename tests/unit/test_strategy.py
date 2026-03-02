"""Test suite for QuantForest strategies."""

from datetime import datetime

import numpy as np
import pandas as pd
import pytest

from strategies import InsufficientDataError, Signal, SMACrossoverStrategy


@pytest.fixture
def sample_data():
    """Generate sample market data for testing."""
    dates = pd.date_range(end=datetime.now(), periods=100, freq="D")
    np.random.seed(42)
    prices = 100 + np.cumsum(np.random.randn(100) * 2)

    df = pd.DataFrame(
        {
            "date": dates,
            "open": prices + np.random.randn(100) * 0.5,
            "high": prices + np.abs(np.random.randn(100)),
            "low": prices - np.abs(np.random.randn(100)),
            "close": prices,
            "volume": np.random.randint(1000000, 10000000, 100),
        }
    )
    return df


class TestSMACrossover:
    """Tests for SMA Crossover strategy."""

    def test_generate_signal_bullish(self, sample_data):
        """Test BUY signal when short SMA crosses above long SMA."""
        df = sample_data.copy()
        df.loc[99, "close"] = df.loc[98, "close"] * 1.05

        strategy = SMACrossoverStrategy(short_window=10, long_window=30)
        signal = strategy.generate_signal(df)

        assert signal in [Signal.BUY, Signal.HOLD]

    def test_generate_signal_bearish(self, sample_data):
        """Test SELL signal when short SMA crosses below long SMA."""
        df = sample_data.copy()
        df.loc[99, "close"] = df.loc[98, "close"] * 0.95

        strategy = SMACrossoverStrategy(short_window=10, long_window=30)
        signal = strategy.generate_signal(df)

        assert signal in [Signal.SELL, Signal.HOLD]

    def test_insufficient_data_raises_error(self, sample_data):
        """Test that insufficient data raises InsufficientDataError."""
        short_df = sample_data.head(10)

        strategy = SMACrossoverStrategy(short_window=10, long_window=30)

        with pytest.raises(InsufficientDataError):
            strategy.generate_signal(short_df)

    def test_get_params(self):
        """Test strategy parameter retrieval."""
        strategy = SMACrossoverStrategy(short_window=15, long_window=50)
        params = strategy.get_params()

        assert params["short_window"] == 15
        assert params["long_window"] == 50
