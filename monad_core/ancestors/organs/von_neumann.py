"""
von Neumann ancestral organ - Game theory.
Analyzes market as strategic game.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class VonNeumannOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("von_neumann")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"game_type": "non_zero_sum", "players": ["buyers", "sellers", "market_makers"], "equilibrium": "nash"}
        return self._create_output(perception, 0.8)


ORGAN_CLASS = VonNeumannOrgan