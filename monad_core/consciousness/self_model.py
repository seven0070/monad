"""
Self-model - Body schema and self/other boundary.
Maintains sense of self in market environment.
"""

from typing import Dict, Any


class SelfModel:
    """Self-modeling for consciousness."""

    def __init__(self):
        self.body_schema = {
            "portfolio": "body",
            "cash": "energy",
            "positions": "limbs",
            "risk_limits": "boundaries"
        }
        self.self_boundary = 0.7  # Strength of self/other distinction

    async def update_schema(self, experience: Dict[str, Any]):
        """Update body schema based on experience."""
        # Simplified schema update
        if "profit" in experience:
            self.body_schema["portfolio"] = "strengthened"
        elif "loss" in experience:
            self.body_schema["portfolio"] = "damaged"

    async def distinguish_self_other(self, entity: str) -> float:
        """Determine if entity is self or other."""
        if entity in ["portfolio", "positions", "cash"]:
            return 0.9  # Self
        else:
            return 0.1  # Other

    async def get_integrity(self) -> float:
        """Get self-integrity measure."""
        return self.self_boundary

    def get_schema(self) -> Dict[str, Any]:
        """Get current body schema."""
        return self.body_schema