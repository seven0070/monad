"""
Registry for ancestral organs.
Manages activation and coordination of organs.
"""

import importlib
import pkgutil
from typing import List, Dict
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class AncestorRegistry:
    """Registry for managing ancestral organs."""

    _organs: Dict[str, BaseOrgan] = {}
    _active_organs: List[str] = []

    @classmethod
    async def initialize(cls):
        """Initialize and load all ancestral organs."""
        # Import all organ modules from organs directory
        import monad_core.ancestors.organs as organs_module

        # Load top-level organs
        for importer, modname, ispkg in pkgutil.iter_modules(organs_module.__path__):
            if ispkg:  # Skip packages (like 'meta')
                continue
            module = importlib.import_module(f"monad_core.ancestors.organs.{modname}")
            if hasattr(module, 'ORGAN_CLASS'):
                organ_class = getattr(module, 'ORGAN_CLASS')
                organ_instance = organ_class()
                cls._organs[organ_instance.name] = organ_instance

        # Load meta-cognitive organs from subdirectories
        try:
            import monad_core.ancestors.organs.meta as meta_module
            for importer, modname, ispkg in pkgutil.iter_modules(meta_module.__path__):
                module = importlib.import_module(f"monad_core.ancestors.organs.meta.{modname}")
                if hasattr(module, 'ORGAN_CLASS'):
                    organ_class = getattr(module, 'ORGAN_CLASS')
                    organ_instance = organ_class()
                    cls._organs[organ_instance.name] = organ_instance
        except (ImportError, AttributeError):
            pass  # Meta organs not present, continue with regular organs

        # Activate all by default (can be configured later)
        cls._active_organs = list(cls._organs.keys())

    @classmethod
    async def perceive_all(cls, input_data: PerceptionInput) -> List[PerceptionOutput]:
        """Run perception through all active organs."""
        perceptions = []
        for organ_name in cls._active_organs:
            organ = cls._organs[organ_name]
            perception = await organ.perceive(input_data)
            perceptions.append(perception)
        return perceptions

    @classmethod
    def get_active_organs(cls) -> List[str]:
        """Get list of active organ names."""
        return cls._active_organs.copy()

    @classmethod
    def activate_organ(cls, name: str):
        """Activate a specific organ."""
        if name in cls._organs and name not in cls._active_organs:
            cls._active_organs.append(name)

    @classmethod
    def deactivate_organ(cls, name: str):
        """Deactivate a specific organ."""
        if name in cls._active_organs:
            cls._active_organs.remove(name)