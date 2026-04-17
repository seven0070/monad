"""
Immortal Jellyfish ancestral organ - Transdifferentiation and reversal.
Analyzes market opportunities for reset and rejuvenation.
"""

import numpy as np
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class ImmortalJellyfishOrgan(BaseOrgan):
    """Transdifferentiation analysis for market reset opportunities."""

    def __init__(self):
        super().__init__("immortal_jellyfish")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze potential for market rejuvenation and reset."""
        market_data = input_data.market_data

        prices = market_data.get("prices", [])
        if len(prices) < 20:
            return self._create_output({"error": "Insufficient data for rejuvenation analysis"}, 0.0)

        # Analyze rejuvenation potential
        stress_level = self._calculate_stress_level(prices)
        reset_potential = self._assess_reset_potential(prices)
        rejuvenation_score = self._calculate_rejuvenation_score(stress_level, reset_potential)

        perception = {
            "stress_level": stress_level,
            "reset_potential": reset_potential,
            "rejuvenation_score": rejuvenation_score,
            "recommended_action": "reset" if rejuvenation_score > 0.7 else "persist"
        }

        confidence = 0.6  # Biological analogies are probabilistic

        return self._create_output(perception, confidence)

    def _calculate_stress_level(self, prices: list) -> float:
        """Calculate market 'stress' as deviation from long-term trend."""
        if len(prices) < 10:
            return 0.5

        # Use exponential moving average as baseline
        alpha = 0.1
        ema = [prices[0]]
        for price in prices[1:]:
            ema.append(alpha * price + (1 - alpha) * ema[-1])

        # Stress as average deviation from EMA
        deviations = [abs(p - e) / e for p, e in zip(prices, ema)]
        return min(1.0, np.mean(deviations) * 10)  # Scale to 0-1

    def _assess_reset_potential(self, prices: list) -> float:
        """Assess potential for significant reset/reversal."""
        if len(prices) < 20:
            return 0.0

        # Look for support/resistance breakouts
        recent_low = min(prices[-10:])
        historical_low = min(prices[:-10])

        # Potential increases as we approach historical lows
        if historical_low > 0:
            proximity = (recent_low - historical_low) / historical_low
            return max(0.0, 1.0 - proximity)  # Higher when closer to historical low
        return 0.0

    def _calculate_rejuvenation_score(self, stress: float, reset_potential: float) -> float:
        """Calculate overall rejuvenation potential."""
        # High stress + high reset potential = good rejuvenation opportunity
        return (stress * 0.6 + reset_potential * 0.4)


ORGAN_CLASS = ImmortalJellyfishOrgan