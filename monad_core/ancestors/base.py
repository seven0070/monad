"""
Base class for ancestral organs.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any
from monad_core.api.models import PerceptionInput, PerceptionOutput


class BaseOrgan(ABC):
    """Abstract base class for all ancestral organs."""

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Process input data and return perception output."""
        pass

    def _create_output(self, perception: Dict[str, Any], confidence: float) -> PerceptionOutput:
        """Helper to create standardized output."""
        return PerceptionOutput(
            organ_name=self.name,
            perception=perception,
            confidence=confidence
        )