"""
Rogers ancestral organ - Humanistic psychology.
Analyzes self-actualization in market behavior.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class RogersOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("rogers")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"self_concept": "rational_actor", "congruence": 0.8, "unconditional_regard": 0.6, "actualizing_tendency": "strong"}
        return self._create_output(perception, 0.7)


ORGAN_CLASS = RogersOrgan