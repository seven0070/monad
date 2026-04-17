"""
Global Workspace Theory (GNW) implementation.
Manages competition and ignition for conscious decision-making.
"""

from typing import List, Dict, Any
from monad_core.api.models import PerceptionOutput, DecisionInput, TradeDecision


class GlobalWorkspace:
    """Global Workspace for consciousness simulation."""

    @staticmethod
    async def integrate_perceptions(perceptions: List[PerceptionOutput]) -> Dict[str, Any]:
        """Integrate multiple perceptions into coherent understanding."""
        # Simplified integration - weighted average by confidence
        integrated = {}
        total_confidence = sum(p.confidence for p in perceptions)

        if total_confidence == 0:
            return {"error": "No confident perceptions"}

        # Weight perceptions by confidence
        for perception in perceptions:
            weight = perception.confidence / total_confidence
            for key, value in perception.perception.items():
                if isinstance(value, (int, float)):
                    integrated[key] = integrated.get(key, 0) + value * weight
                elif key not in integrated:
                    integrated[key] = value

        return integrated

    @staticmethod
    async def make_decision(integrated_data: Dict[str, Any], portfolio_state: Dict[str, float]) -> TradeDecision:
        """Make trading decision based on integrated perceptions."""
        # Simplified decision logic
        momentum = integrated_data.get("momentum", 0)
        entropy = integrated_data.get("entropy", 0.5)

        if momentum > 0.1 and entropy < 0.7:
            action = "BUY"
            confidence = min(0.8, momentum * 2)
        elif momentum < -0.1:
            action = "SELL"
            confidence = min(0.8, abs(momentum) * 2)
        else:
            action = "HOLD"
            confidence = 0.6

        return TradeDecision(
            action=action,
            symbol="DEFAULT",  # Would be determined by context
            quantity=100,  # Simplified
            reasoning=f"Based on momentum {momentum:.2f} and entropy {entropy:.2f}",
            confidence=confidence,
            constitutional_checks=[]
        )

    @staticmethod
    async def get_consciousness_level() -> float:
        """Get current consciousness level (Phi)."""
        return 0.7  # Simplified

    @staticmethod
    async def get_metrics() -> Dict[str, float]:
        """Get consciousness metrics."""
        return {
            "workspace_activation": 0.8,
            "attention_focus": 0.75,
            "integration_quality": 0.7
        }