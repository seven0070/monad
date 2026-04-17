"""
Darwin ancestral organ - Evolutionary adaptation patterns.
Analyzes market survival and adaptation strategies.
"""

import numpy as np
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class DarwinOrgan(BaseOrgan):
    """Evolutionary analysis of market strategies."""

    def __init__(self):
        super().__init__("darwin")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze market data through evolutionary lens."""
        market_data = input_data.market_data

        prices = market_data.get("prices", [])
        volumes = market_data.get("volumes", [])

        if not prices:
            return self._create_output({"error": "No price data"}, 0.0)

        # Analyze adaptation patterns
        fitness_score = self._calculate_fitness(prices)
        selection_pressure = self._assess_selection_pressure(prices, volumes)
        mutation_rate = self._estimate_mutation_rate(prices)

        perception = {
            "fitness_score": fitness_score,
            "selection_pressure": selection_pressure,
            "mutation_rate": mutation_rate,
            "adaptation_strategy": self._recommend_strategy(fitness_score, selection_pressure)
        }

        confidence = 0.7  # Evolutionary analysis is inherently uncertain

        return self._create_output(perception, confidence)

    def _calculate_fitness(self, prices: list) -> float:
        """Calculate market 'fitness' based on trend strength."""
        if len(prices) < 10:
            return 0.5

        # Fitness as trend persistence
        returns = [prices[i]/prices[i-1] - 1 for i in range(1, len(prices))]
        positive_trend = sum(1 for r in returns if r > 0) / len(returns)

        return positive_trend

    def _assess_selection_pressure(self, prices: list, volumes: list) -> float:
        """Assess competitive pressure in the market."""
        if not volumes:
            return 0.5

        # High volume relative to price movement indicates pressure
        price_volatility = np.std(prices) / np.mean(prices)
        volume_intensity = np.mean(volumes) / max(volumes) if volumes else 0.5

        return min(1.0, price_volatility * volume_intensity)

    def _estimate_mutation_rate(self, prices: list) -> float:
        """Estimate rate of sudden changes (mutations)."""
        if len(prices) < 5:
            return 0.0

        # Large jumps relative to average movement
        avg_move = np.mean([abs(prices[i] - prices[i-1]) for i in range(1, len(prices))])
        large_jumps = sum(1 for i in range(1, len(prices))
                          if abs(prices[i] - prices[i-1]) > 3 * avg_move)

        return large_jumps / len(prices)

    def _recommend_strategy(self, fitness: float, pressure: float) -> str:
        """Recommend evolutionary strategy."""
        if fitness > 0.6 and pressure < 0.4:
            return "exploit"
        elif pressure > 0.7:
            return "diversify"
        else:
            return "adapt"


ORGAN_CLASS = DarwinOrgan