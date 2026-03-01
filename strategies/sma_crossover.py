"""SMA Crossover strategy."""

import pandas as pd

from features.technical import calculate_sma
from strategies.base import BaseStrategy, InsufficientDataError, Signal


class SMACrossoverStrategy(BaseStrategy):
    """Simple Moving Average Crossover Strategy."""

    def __init__(self, short_window: int = 20, long_window: int = 50) -> None:
        super().__init__("SMA_Crossover")
        self.short_window = short_window
        self.long_window = long_window

    def generate_signal(self, data: pd.DataFrame) -> Signal:
        """Generate signal based on SMA crossover."""
        if len(data) < self.long_window:
            raise InsufficientDataError(f"Need at least {self.long_window} data points")

        close = data["close"]
        short_sma = calculate_sma(close, self.short_window)
        long_sma = calculate_sma(close, self.long_window)

        if short_sma.iloc[-1] > long_sma.iloc[-1]:
            if short_sma.iloc[-2] <= long_sma.iloc[-2]:
                return Signal.BUY
            return Signal.HOLD
        elif short_sma.iloc[-1] < long_sma.iloc[-1]:
            if short_sma.iloc[-2] >= long_sma.iloc[-2]:
                return Signal.SELL
            return Signal.HOLD
        return Signal.HOLD

    def get_params(self) -> dict:
        return {"short_window": self.short_window, "long_window": self.long_window}
