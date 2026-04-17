"""
Aegis - Risk limits, circuit breakers, stop-loss.
Protects system from catastrophic losses.
"""

from typing import Dict, Any


class Aegis:
    """Risk management and protection system."""

    DEFAULT_LIMITS = {
        "max_drawdown": 0.1,  # 10% max drawdown
        "max_position_size": 0.05,  # 5% of portfolio
        "max_daily_loss": 0.05,  # 5% daily loss limit
        "circuit_breaker_threshold": 0.15  # 15% move triggers breaker
    }

    def __init__(self):
        self.portfolio_value = 100000  # Starting value
        self.daily_pnl = 0
        self.circuit_breaker_active = False

    async def check_risk_limits(self, proposed_trade: Dict[str, Any]) -> Dict[str, Any]:
        """Check if proposed trade violates risk limits."""
        violations = []

        trade_value = proposed_trade.get("quantity", 0) * proposed_trade.get("price", 1)
        position_pct = trade_value / self.portfolio_value

        if position_pct > self.DEFAULT_LIMITS["max_position_size"]:
            violations.append("Position size exceeds limit")

        if self.daily_pnl < -self.portfolio_value * self.DEFAULT_LIMITS["max_daily_loss"]:
            violations.append("Daily loss limit exceeded")

        return {
            "approved": len(violations) == 0,
            "violations": violations,
            "position_percentage": position_pct
        }

    async def apply_stop_loss(self, current_price: float, entry_price: float) -> bool:
        """Apply stop-loss logic."""
        loss_pct = (entry_price - current_price) / entry_price
        return loss_pct > 0.05  # 5% stop loss

    async def circuit_breaker_check(self, price_change: float) -> bool:
        """Check if circuit breaker should be triggered."""
        if abs(price_change) > self.DEFAULT_LIMITS["circuit_breaker_threshold"]:
            self.circuit_breaker_active = True
            return True
        return False

    async def update_portfolio(self, pnl: float):
        """Update portfolio value and risk metrics."""
        self.portfolio_value += pnl
        self.daily_pnl += pnl

    def get_risk_status(self) -> Dict[str, Any]:
        """Get current risk status."""
        return {
            "portfolio_value": self.portfolio_value,
            "daily_pnl": self.daily_pnl,
            "circuit_breaker": self.circuit_breaker_active,
            "risk_limits": self.DEFAULT_LIMITS
        }