"""Feature pipeline for model input."""

import logging

import pandas as pd

from data.collectors import collector
from features.technical import add_all_indicators

logger = logging.getLogger(__name__)


class FeaturePipeline:
    """Manages feature generation for ML models."""

    def __init__(self, symbols: list[str]) -> None:
        self.symbols = symbols

    def generate_features(self, symbol: str) -> pd.DataFrame:
        """Generate features for a symbol."""
        logger.info(f"Generating features for {symbol}")
        df = collector.fetch_historical(symbol)
        if not collector.validate_data(df):
            raise ValueError(f"Invalid data for {symbol}")
        features_df = add_all_indicators(df)
        return features_df

    def generate_labels(
        self,
        df: pd.DataFrame,
        threshold: float = 0.02,
    ) -> pd.Series:
        """Generate labels: 1 (buy), -1 (sell), 0 (hold)."""
        future_returns = df["close"].shift(-1) / df["close"] - 1
        labels = pd.Series(0, index=df.index)
        labels[future_returns > threshold] = 1
        labels[future_returns < -threshold] = -1
        return labels

    def get_training_data(self, symbol: str) -> tuple[pd.DataFrame, pd.Series]:
        """Get features and labels for training."""
        df = self.generate_features(symbol)
        labels = self.generate_labels(df)
        feature_cols = [c for c in df.columns if c not in ["close", "volume", "date"]]
        x = df[feature_cols]
        y = labels
        return x, y
