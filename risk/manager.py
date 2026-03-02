"""Risk management module."""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class RiskLimits:
    """Risk limits configuration."""

    max_position_size: float = 0.1
    stop_loss: float = 0.02
    take_profit: float = 0.05
    max_drawdown: float = 0.15


class RiskLimitExceededError(Exception):
    """Raised when a trade exceeds risk limits."""

    pass


class RiskManager:
    """Manages trading risk and enforces limits."""

    def __init__(self, limits: RiskLimits | None = None) -> None:
        self.limits = limits or RiskLimits()
        self.positions: dict[str, float] = {}
        self.equity_curve: list[float] = [100000.0]

    def check_position_size(self, symbol: str, value: float) -> bool:
        """Check if position size is within limits."""
        current_equity = self.equity_curve[-1]
        position_ratio = value / current_equity
        if position_ratio > self.limits.max_position_size:
            logger.warning(f"Position size {position_ratio:.2%} exceeds limit")
            return False
        return True

    def check_stop_loss(self, entry_price: float, current_price: float, direction: int) -> bool:
        """Check if stop loss is triggered."""
        if direction == 1:
            loss = (entry_price - current_price) / entry_price
        else:
            loss = (current_price - entry_price) / entry_price
        if loss > self.limits.stop_loss:
            logger.warning(f"Stop loss triggered: {loss:.2%}")
            return True
        return False

    def check_take_profit(self, entry_price: float, current_price: float, direction: int) -> bool:
        """Check if take profit target is reached."""
        if direction == 1:
            profit = (current_price - entry_price) / entry_price
        else:
            profit = (entry_price - current_price) / entry_price
        if profit >= self.limits.take_profit:
            logger.info(f"Take profit reached: {profit:.2%}")
            return True
        return False

    def check_drawdown(self) -> bool:
        """Check if max drawdown is exceeded."""
        if len(self.equity_curve) < 2:
            return False
        peak = max(self.equity_curve)
        current = self.equity_curve[-1]
        drawdown = (peak - current) / peak
        if drawdown > self.limits.max_drawdown:
            logger.critical(f"Max drawdown exceeded: {drawdown:.2%}")
            return True
        return False

    def calculate_position_size(
        self,
        symbol: str,
        price: float,
        direction: int,
    ) -> float:
        """Calculate position size based on risk rules."""
        current_equity = self.equity_curve[-1]
        max_position_value = current_equity * self.limits.max_position_size
        shares = int(max_position_value / price)
        return shares

    def update_equity(self, value: float) -> None:
        """Update equity curve."""
        self.equity_curve.append(value)
        self.check_drawdown()
