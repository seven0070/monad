"""
Vygotsky ancestral organ - Sociocultural theory.
Analyzes cultural tools and social mediation in markets.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class VygotskyOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("vygotsky")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"zone_proximal_development": "advanced_strategies", "cultural_tools": ["technical_analysis"], "scaffolding": "needed"}
        return self._create_output(perception, 0.7)


ORGAN_CLASS = VygotskyOrgan