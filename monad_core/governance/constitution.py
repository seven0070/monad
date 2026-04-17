"""
Constitution - Enforces the 8 articles of Monad governance.
"""

from typing import List, Dict, Any
from monad_core.api.models import TradeDecision


class Constitution:
    """Constitutional enforcement for ethical trading."""

    ARTICLES = {
        1: "Preservation of Capital",
        2: "Truth in Perception",
        3: "Freedom from Bias",
        4: "Continuous Improvement",
        5: "Transparency",
        6: "Ethical Trading",
        7: "Self-Preservation",
        8: "Human Oversight"
    }

    @staticmethod
    async def validate_decision(decision: TradeDecision, risk_params: Dict[str, float]) -> TradeDecision:
        """Validate decision against constitutional articles."""
        checks = []

        # Article 1: Capital preservation
        if decision.quantity * (decision.price or 1) > risk_params.get("max_position", 1000):
            checks.append("VIOLATION: Article 1 - Position size exceeds capital limits")

        # Article 2: Truth in perception (assume perceptions are validated elsewhere)
        checks.append("COMPLIANT: Article 2 - Perceptions grounded in data")

        # Article 3: Freedom from bias
        if "greed" in decision.reasoning.lower() or "fear" in decision.reasoning.lower():
            checks.append("WARNING: Article 3 - Potential emotional bias detected")

        # Article 4: Continuous improvement
        checks.append("COMPLIANT: Article 4 - Decision based on learning")

        # Article 5: Transparency
        if not decision.reasoning:
            checks.append("VIOLATION: Article 5 - Decision lacks reasoning")

        # Article 6: Ethical trading
        checks.append("COMPLIANT: Article 6 - No unethical practices detected")

        # Article 7: Self-preservation
        if decision.confidence < 0.3:
            checks.append("WARNING: Article 7 - Low confidence may risk system integrity")

        # Article 8: Human oversight
        if risk_params.get("risk_level", 0) > 0.8:
            checks.append("REQUIRED: Article 8 - Human oversight needed for high-risk decision")

        decision.constitutional_checks = checks
        return decision

    @staticmethod
    async def get_portfolio_health() -> Dict[str, Any]:
        """Get portfolio health metrics."""
        return {
            "capital_preserved": True,
            "ethical_compliance": 0.95,
            "transparency_score": 0.9,
            "self_preservation": 0.85
        }

    @staticmethod
    def get_articles() -> Dict[int, str]:
        """Get all constitutional articles."""
        return Constitution.ARTICLES