"""
Shannon ancestral organ - Information theory analysis.
Measures entropy and information content in market signals.
"""

import numpy as np
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class ShannonOrgan(BaseOrgan):
    """Information-theoretic analysis of market data."""

    def __init__(self):
        super().__init__("shannon")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze information content and entropy."""
        market_data = input_data.market_data
        prices = market_data.get("prices", [])

        if len(prices) < 10:
            return self._create_output({"error": "Insufficient data"}, 0.0)

        entropy = self._calculate_entropy(prices)
        channel_capacity = self._estimate_channel_capacity(prices)

        perception = {
            "entropy_bits": entropy,
            "channel_capacity": channel_capacity,
            "information_efficiency": entropy / channel_capacity if channel_capacity > 0 else 0
        }

        return self._create_output(perception, 0.8)

    def _calculate_entropy(self, prices: list) -> float:
        """Calculate Shannon entropy of price movements."""
        returns = np.diff(prices) / prices[:-1]
        hist, _ = np.histogram(returns, bins=20, density=True)
        hist = hist[hist > 0]  # Remove zeros
        return -np.sum(hist * np.log2(hist)) * (np.diff(np.histogram(returns, bins=20)[1])[0])

    def _estimate_channel_capacity(self, prices: list) -> float:
        """Estimate information channel capacity."""
        return np.log2(len(set(prices)))  # Simplified


ORGAN_CLASS = ShannonOrgan