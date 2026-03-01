"""Strategies package."""

from strategies.base import BaseStrategy, InsufficientDataError, Signal
from strategies.hybrid import HybridStrategy
from strategies.sma_crossover import SMACrossoverStrategy

__all__ = [
    "BaseStrategy",
    "InsufficientDataError",
    "Signal",
    "SMACrossoverStrategy",
    "HybridStrategy",
]
