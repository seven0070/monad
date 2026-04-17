"""
Maslow ancestral organ - Hierarchy of needs.
Maps market motivations to psychological needs.
"""

from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class MaslowOrgan(BaseOrgan):
    def __init__(self):
        super().__init__("maslow")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        perception = {"current_need": "self_actualization", "hierarchy_level": 5, "deficit_needs": ["security"], "growth_needs": ["achievement"]}
        return self._create_output(perception, 0.7)


ORGAN_CLASS = MaslowOrgan