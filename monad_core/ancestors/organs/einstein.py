"""
Einstein ancestral organ - Relativity and space-time analysis.
Considers time dilation effects in market perception.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class EinsteinOrgan(BaseOrgan):
    """Relativistic analysis of market time and space."""

    def __init__(self):
        super().__init__("einstein")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze market through relativistic lens."""
        market_data = input_data.market_data
        prices = market_data.get("prices", [])

        if not prices:
            return self._create_output({"error": "No price data"}, 0.0)

        # Simplified relativistic analysis
        time_dilation = self._calculate_time_dilation(prices)
        space_curvature = self._assess_market_curvature(prices)

        perception = {
            "time_dilation_factor": time_dilation,
            "market_curvature": space_curvature,
            "relativistic_effects": "significant" if time_dilation > 1.1 else "minimal"
        }

        return self._create_output(perception, 0.65)

    def _calculate_time_dilation(self, prices: list) -> float:
        """Calculate time dilation based on volatility."""
        if len(prices) < 2:
            return 1.0
        volatility = sum(abs(prices[i] - prices[i-1]) for i in range(1, len(prices))) / len(prices)
        return 1 + volatility * 0.1  # Simplified

    def _assess_market_curvature(self, prices: list) -> float:
        """Assess market 'curvature' as deviation from linear trend."""
        if len(prices) < 3:
            return 0.0
        # Simplified curvature calculation
        return abs(prices[-1] - prices[0]) / len(prices)


ORGAN_CLASS = EinsteinOrgan