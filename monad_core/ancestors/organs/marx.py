"""
Marx ancestral organ - Historical materialism.
Analyzes economic base and superstructure in markets.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class MarxOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("marx")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"economic_base": "production_means", "superstructure": "price_discovery", "class_struggle": "buyers_vs_sellers"}
        return self._create_output(perception, 0.8)


ORGAN_CLASS = MarxOrgan