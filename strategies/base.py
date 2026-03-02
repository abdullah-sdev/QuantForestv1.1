"""Base strategy class and trading signals."""

from abc import ABC, abstractmethod
from enum import Enum
from typing import Any

import pandas as pd


class Signal(Enum):
    """Trading signals."""

    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"


class BaseStrategy(ABC):
    """Base class for all trading strategies."""

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def generate_signal(self, data: pd.DataFrame) -> Signal:
        """Generate trading signal from market data."""
        pass

    def get_params(self) -> dict[str, Any]:
        """Get strategy parameters."""
        return {}


class InsufficientDataError(Exception):
    """Raised when there's insufficient data for analysis."""

    pass
