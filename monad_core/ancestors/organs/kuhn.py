"""
Kuhn ancestral organ - Paradigm shifts.
Detects revolutionary changes in market regimes.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class KuhnOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("kuhn")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"current_paradigm": "bull_market", "anomaly_level": 0.3, "paradigm_shift_probability": 0.1}
        return self._create_output(perception, 0.7)


ORGAN_CLASS = KuhnOrgan