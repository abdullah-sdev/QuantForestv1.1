"""Hybrid strategy combining ML and technical indicators."""

import pandas as pd

from features.technical import calculate_rsi, calculate_sma
from models import RandomForestModel
from strategies.base import BaseStrategy, Signal


class HybridStrategy(BaseStrategy):
    """Hybrid strategy using ML predictions + technical indicators."""

    def __init__(self, model: RandomForestModel) -> None:
        super().__init__("Hybrid")
        self.model = model

    def generate_signal(self, data: pd.DataFrame) -> Signal:
        """Generate signal using ML model and technical filters."""
        if self.model is None:
            return Signal.HOLD

        features = data.drop(columns=["close", "volume", "date"], errors="ignore")
        features = features.dropna()

        if features.empty:
            return Signal.HOLD

        prediction = self.model.predict(features.tail(1))[0]

        rsi = calculate_rsi(data["close"]).iloc[-1]
        sma_20 = calculate_sma(data["close"], 20).iloc[-1]
        current_price = data["close"].iloc[-1]

        if rsi > 70 and prediction == 1:
            return Signal.SELL
        if rsi < 30 and prediction == -1:
            return Signal.BUY

        if prediction == 1 and current_price > sma_20:
            return Signal.BUY
        if prediction == -1 and current_price < sma_20:
            return Signal.SELL

        return Signal.HOLD
