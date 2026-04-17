"""
Embodied Cognition ancestral organ - Physical Stakes Integration.
Based on embodied cognition: true intelligence requires a body with real stakes.
Grounds decisions in physical consequences to Monad's "body" (capital, integrity).
"""

import numpy as np
from typing import Dict, Any
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class EmbodiedCognitionOrgan(BaseOrgan):
    """Grounds decision-making in physical consequences to system integrity."""

    def __init__(self):
        super().__init__("embodied_cognition")
        self.somatic_history = []

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Generate somatic markers based on physical stakes."""
        market_data = input_data.market_data
        prices = market_data.get("prices", [])
        context = input_data.context or {}

        if not prices:
            return self._create_output({"error": "No price data for embodiment"}, 0.0)

        # Get portfolio health (Monad's "body")
        portfolio_state = context.get("portfolio_state", {})
        portfolio_value = portfolio_state.get("value", 100000)
        max_drawdown = portfolio_state.get("max_drawdown", 0.1)
        current_drawdown = portfolio_state.get("current_drawdown", 0.0)

        # Calculate somatic markers
        body_threat_level = self._calculate_body_threat(current_drawdown, max_drawdown)
        body_integrity = self._calculate_body_integrity(portfolio_value, prices)
        somatic_marker = self._generate_somatic_marker(body_threat_level, body_integrity)

        # Track somatic history
        self.somatic_history.append({
            "threat_level": body_threat_level,
            "integrity": body_integrity,
            "somatic_marker": somatic_marker
        })

        perception = {
            "somatic_marker": somatic_marker,  # 0=safe, 1=existential threat
            "body_integrity": body_integrity,
            "threat_level": body_threat_level,
            "survival_instinct": "dormant" if somatic_marker < 0.3 else "active" if somatic_marker > 0.7 else "cautious",
            "embodied_signal": self._interpret_somatic_marker(somatic_marker),
            "capital_safety": self._assess_capital_safety(current_drawdown, max_drawdown)
        }

        confidence = 0.9  # High confidence in system integrity metrics

        return self._create_output(perception, confidence)

    def _calculate_body_threat(self, current_drawdown: float, max_drawdown: float) -> float:
        """Calculate immediate threat to system integrity (body threat level)."""
        if max_drawdown <= 0:
            return 0.0

        # Threat increases as we approach the max drawdown ceiling
        threat_ratio = current_drawdown / max_drawdown

        # Critical zone: when close to maximum allowed drawdown
        threat_level = min(1.0, threat_ratio * 1.2)

        return float(threat_level)

    def _calculate_body_integrity(self, portfolio_value: float, prices: list) -> float:
        """Calculate overall physical integrity of the trading body."""
        if portfolio_value <= 0 or not prices:
            return 0.0

        # Base integrity: normalized portfolio value (assume 100k is optimal)
        base_integrity = min(1.0, portfolio_value / 100000)

        # Market correlation: how stable is the environment?
        if len(prices) >= 5:
            price_volatility = np.std(np.diff(prices)) / np.mean(prices)
            # High volatility damages integrity
            market_stability = 1.0 - min(1.0, price_volatility * 5)
        else:
            market_stability = 0.5

        # Combined integrity = portfolio health * market stability
        integrity = base_integrity * market_stability

        return float(np.clip(integrity, 0.0, 1.0))

    def _generate_somatic_marker(self, threat_level: float, body_integrity: float) -> float:
        """Generate somatic marker integrating threat and integrity."""
        # Somatic marker combines threat avoidance and body integrity
        # High threat OR low integrity = high somatic marker (danger signal)

        risk_signal = threat_level * 0.6  # Threat weight
        integrity_signal = (1.0 - body_integrity) * 0.4  # Integrity loss weight

        somatic_marker = risk_signal + integrity_signal

        return float(np.clip(somatic_marker, 0.0, 1.0))

    def _interpret_somatic_marker(self, somatic_marker: float) -> str:
        """Interpret numerical somatic marker as feeling."""
        if somatic_marker > 0.8:
            return "panic_existential_threat"
        elif somatic_marker > 0.6:
            return "fear_protect_capital"
        elif somatic_marker > 0.4:
            return "caution_conserve"
        elif somatic_marker > 0.2:
            return "comfort_neutral"
        else:
            return "calm_opportunity_seeking"

    def _assess_capital_safety(self, current_drawdown: float, max_drawdown: float) -> Dict[str, Any]:
        """Assess capital safety in terms of embodied cognition."""
        if max_drawdown <= 0:
            return {"status": "infinite_runway", "buffer": 1.0}

        remaining_buffer = max_drawdown - current_drawdown
        buffer_percent = remaining_buffer / max_drawdown

        if buffer_percent > 0.5:
            status = "comfortable"
        elif buffer_percent > 0.2:
            status = "careful"
        elif buffer_percent > 0.05:
            status = "critical"
        else:
            status = "existential"

        return {
            "status": status,
            "buffer": float(buffer_percent),
            "remaining_drawdown_room": float(remaining_buffer),
            "urgency": 1.0 - buffer_percent  # 0 = no urgency, 1 = maximum urgency
        }

    def get_somatic_history(self, limit: int = 10) -> list:
        """Get recent somatic marker history."""
        return self.somatic_history[-limit:] if self.somatic_history else []


ORGAN_CLASS = EmbodiedCognitionOrgan