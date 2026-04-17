"""
Turing ancestral organ - Computational complexity analysis.
Evaluates market predictability and computational requirements.
"""

import numpy as np
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class TuringOrgan(BaseOrgan):
    """Computational complexity assessment of market patterns."""

    def __init__(self):
        super().__init__("turing")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze computational complexity of market data."""
        market_data = input_data.market_data

        prices = market_data.get("prices", [])
        if len(prices) < 50:
            return self._create_output({"error": "Insufficient data for complexity analysis"}, 0.0)

        # Calculate complexity measures
        entropy = self._calculate_entropy(prices)
        predictability = self._assess_predictability(prices)
        computational_class = self._determine_complexity_class(entropy, predictability)

        perception = {
            "entropy": entropy,
            "predictability": predictability,
            "complexity_class": computational_class,
            "turing_degree": "partial_recursive" if predictability > 0.3 else "non_recursive"
        }

        confidence = 0.75

        return self._create_output(perception, confidence)

    def _calculate_entropy(self, prices: list) -> float:
        """Calculate Shannon entropy of price changes."""
        if len(prices) < 2:
            return 0.0

        returns = [prices[i]/prices[i-1] - 1 for i in range(1, len(prices))]
        # Discretize returns into bins
        bins = np.histogram(returns, bins=10)[0]
        bins = bins / np.sum(bins)

        # Calculate entropy
        entropy = -np.sum(bins * np.log2(bins + 1e-10))
        return entropy / np.log2(10)  # Normalize to 0-1

    def _assess_predictability(self, prices: list) -> float:
        """Assess how predictable the price series is."""
        if len(prices) < 20:
            return 0.0

        # Use autocorrelation as predictability measure
        returns = [prices[i]/prices[i-1] - 1 for i in range(1, len(prices))]
        autocorr = np.correlate(returns, returns, mode='full')
        max_autocorr = np.max(np.abs(autocorr[len(autocorr)//2 + 1:]))

        return min(1.0, max_autocorr)

    def _determine_complexity_class(self, entropy: float, predictability: float) -> str:
        """Determine computational complexity class."""
        if predictability > 0.7:
            return "P"  # Polynomial time
        elif entropy < 0.3:
            return "NP"  # Non-deterministic polynomial
        else:
            return "PSPACE"  # Polynomial space


ORGAN_CLASS = TuringOrgan