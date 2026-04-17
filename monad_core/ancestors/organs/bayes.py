"""
Bayes ancestral organ - Probabilistic reasoning.
Updates beliefs based on market evidence.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class BayesOrgan(BaseOrgan):
    """Bayesian analysis of market probabilities."""

    def __init__(self):
        super().__init__("bayes")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Apply Bayesian reasoning to market data."""
        market_data = input_data.market_data
        prices = market_data.get("prices", [])

        if not prices:
            return self._create_output({"error": "No data"}, 0.0)

        prior_belief = 0.5  # Neutral prior
        likelihood = self._calculate_likelihood(prices)
        posterior = self._bayesian_update(prior_belief, likelihood)

        perception = {
            "prior_belief": prior_belief,
            "likelihood": likelihood,
            "posterior_belief": posterior,
            "evidence_strength": abs(posterior - prior_belief)
        }

        return self._create_output(perception, 0.7)

    def _calculate_likelihood(self, prices: list) -> float:
        """Calculate likelihood of upward trend."""
        if len(prices) < 2:
            return 0.5
        positive_days = sum(1 for i in range(1, len(prices)) if prices[i] > prices[i-1])
        return positive_days / (len(prices) - 1)

    def _bayesian_update(self, prior: float, likelihood: float) -> float:
        """Simple Bayesian update."""
        # Simplified Bayes: P(H|E) = P(E|H) * P(H) / P(E)
        # Assuming P(E|¬H) = 1 - likelihood
        posterior = (likelihood * prior) / (likelihood * prior + (1 - likelihood) * (1 - prior))
        return posterior


ORGAN_CLASS = BayesOrgan