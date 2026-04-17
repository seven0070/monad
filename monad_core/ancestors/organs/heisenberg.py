"""
Heisenberg ancestral organ - Uncertainty principle.
Analyzes observation effects on market behavior.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class HeisenbergOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("heisenberg")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        market_data = input_data.market_data
        prices = market_data.get("prices", [])

        uncertainty = len(prices) * 0.01 if prices else 0.5  # Simplified

        perception = {
            "position_uncertainty": uncertainty,
            "momentum_uncertainty": 1 / uncertainty if uncertainty > 0 else 0,
            "observation_effect": "significant" if uncertainty > 0.7 else "minimal"
        }
        return self._create_output(perception, 0.75)


ORGAN_CLASS = HeisenbergOrgan