"""
Observer ancestral organ - Reality Collapse Awareness.
Based on quantum observer effect: attention collapses probabilities into reality.
Monitors where Monad's attention is focused and calculates market scenarios.
"""

import numpy as np
from typing import List, Dict, Any
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class ObserverOrgan(BaseOrgan):
    """Quantum observer effect applied to market perception."""

    def __init__(self):
        super().__init__("observer")
        self.attention_history = []
        self.observed_scenarios = []

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Monitor attention and collapse market probabilities."""
        market_data = input_data.market_data
        prices = market_data.get("prices", [])

        if not prices:
            return self._create_output({"error": "No price data for observation"}, 0.0)

        # Calculate attention weights based on price movements
        attention_weights = self._calculate_attention_weights(prices)

        # Determine which scenario is being "observed" into existence
        observed_outcome = self._collapse_probability(prices, attention_weights)

        # Store observation history
        self.attention_history.append(attention_weights)
        self.observed_scenarios.append(observed_outcome)

        perception = {
            "observed_outcome": observed_outcome,
            "attention_weight": attention_weights[-1] if attention_weights else 0.5,
            "probability_collapse": self._calculate_collapse_strength(attention_weights),
            "observer_uncertainty": self._calculate_heisenberg_uncertainty(prices),
            "scenario_likelihood": "high" if attention_weights[-1] > 0.7 else "moderate"
        }

        confidence = min(0.85, len(prices) / 200)

        return self._create_output(perception, confidence)

    def _calculate_attention_weights(self, prices: List[float]) -> List[float]:
        """Calculate where attention is focused based on price volatility and movement."""
        if len(prices) < 2:
            return [0.5]

        # Attention concentrates on high-volatility periods
        price_changes = [abs(prices[i] - prices[i-1]) / prices[i-1] for i in range(1, len(prices))]
        max_change = max(price_changes) if price_changes else 1e-6

        # Normalize and smooth attention weights
        attention = [abs(pc) / max_change for pc in price_changes]

        return attention

    def _collapse_probability(self, prices: List[float], attention_weights: List[float]) -> str:
        """Determine which market scenario is being observed into reality."""
        if len(prices) < 3:
            return "equilibrium"

        # Weight the final direction by attention
        recent_direction = np.mean(np.diff(prices[-5:]))
        max_attention = np.mean(attention_weights) if attention_weights else 0.5

        if recent_direction > 0 and max_attention > 0.6:
            return "bullish_collapse"
        elif recent_direction < 0 and max_attention > 0.6:
            return "bearish_collapse"
        else:
            return "equilibrium_maintained"

    def _calculate_collapse_strength(self, attention_weights: List[float]) -> float:
        """Calculate strength of probability collapse."""
        if not attention_weights:
            return 0.0

        # Collapse strength is proportional to attention concentration
        mean_attention = np.mean(attention_weights)
        std_attention = np.std(attention_weights)

        # High concentration of attention = strong collapse
        collapse_strength = mean_attention * (1 - min(1.0, std_attention))

        return float(collapse_strength)

    def _calculate_heisenberg_uncertainty(self, prices: List[float]) -> float:
        """Heisenberg: observing position precisely makes momentum uncertain."""
        if len(prices) < 2:
            return 0.5

        # Position uncertainty (price stability)
        position_uncertainty = np.std(prices) / np.mean(prices) if np.mean(prices) > 0 else 0.5

        # Momentum uncertainty (rate of change)
        momentum = np.diff(prices)
        momentum_uncertainty = np.std(momentum) if len(momentum) > 0 else 0.5

        # Product should be constant (simplified Heisenberg)
        total_uncertainty = min(1.0, position_uncertainty * momentum_uncertainty)

        return float(total_uncertainty)


ORGAN_CLASS = ObserverOrgan