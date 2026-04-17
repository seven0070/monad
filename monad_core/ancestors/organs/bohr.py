"""
Bohr ancestral organ - Quantum complementarity.
Analyzes wave-particle duality in market behavior.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class BohrOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("bohr")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {
            "wave_nature": "trend_following",
            "particle_nature": "mean_reversion",
            "complementarity": "cannot observe both simultaneously",
            "dominant_aspect": "wave"  # Could be dynamic
        }
        return self._create_output(perception, 0.7)


ORGAN_CLASS = BohrOrgan