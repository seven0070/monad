"""
Kant ancestral organ - Categorical imperatives.
Applies moral philosophy to trading ethics.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class KantOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("kant")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"categorical_imperative": "maximize_utility_universally", "ethical_score": 0.7, "duty_based_decision": "hold"}
        return self._create_output(perception, 0.9)


ORGAN_CLASS = KantOrgan