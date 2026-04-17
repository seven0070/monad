"""
Newton ancestral organ - Classical mechanics perception.
Analyzes momentum and force in market movements.
"""

import numpy as np
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class NewtonOrgan(BaseOrgan):
    """Newton's laws applied to market dynamics."""

    def __init__(self):
        super().__init__("newton")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze market data using Newtonian mechanics principles."""
        market_data = input_data.market_data

        # Extract price series
        prices = market_data.get("prices", [])
        if not prices:
            return self._create_output({"error": "No price data"}, 0.0)

        # Calculate momentum (velocity)
        momentum = self._calculate_momentum(prices)

        # Calculate acceleration (rate of change of momentum)
        acceleration = self._calculate_acceleration(momentum)

        # Assess market "forces"
        forces = self._analyze_forces(prices, momentum, acceleration)

        perception = {
            "momentum": momentum[-1] if momentum else 0,
            "acceleration": acceleration[-1] if acceleration else 0,
            "dominant_force": forces.get("dominant", "inertia"),
            "stability_score": forces.get("stability", 0.5)
        }

        confidence = min(0.9, len(prices) / 100)  # Higher confidence with more data

        return self._create_output(perception, confidence)

    def _calculate_momentum(self, prices: list) -> list:
        """Calculate momentum as rate of price change."""
        if len(prices) < 2:
            return []
        return [prices[i] - prices[i-1] for i in range(1, len(prices))]

    def _calculate_acceleration(self, momentum: list) -> list:
        """Calculate acceleration as rate of momentum change."""
        if len(momentum) < 2:
            return []
        return [momentum[i] - momentum[i-1] for i in range(1, len(momentum))]

    def _analyze_forces(self, prices: list, momentum: list, acceleration: list) -> dict:
        """Analyze market forces based on Newtonian principles."""
        if not momentum:
            return {"dominant": "unknown", "stability": 0.0}

        avg_momentum = np.mean(momentum)
        avg_acceleration = np.mean(acceleration) if acceleration else 0

        # Determine dominant force
        if abs(avg_acceleration) > abs(avg_momentum) * 0.1:
            dominant = "acceleration" if avg_acceleration > 0 else "deceleration"
        elif abs(avg_momentum) > np.std(prices) * 0.01:
            dominant = "momentum"
        else:
            dominant = "inertia"

        # Stability score based on force consistency
        stability = 1.0 - min(1.0, np.std(momentum) / (abs(np.mean(momentum)) + 1e-6))

        return {"dominant": dominant, "stability": stability}


ORGAN_CLASS = NewtonOrgan