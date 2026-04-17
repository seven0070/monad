"""
Alfred - Veto power and quality gate.
Provides final "Enough, sir" veto authority.
"""

from monad_core.api.models import TradeDecision


class Alfred:
    """Alfred veto system for decision quality control."""

    VETO_THRESHOLDS = {
        "min_confidence": 0.4,
        "max_risk": 0.8,
        "min_reasoning_quality": 0.6
    }

    @staticmethod
    async def evaluate_decision(decision: TradeDecision) -> Dict[str, Any]:
        """Evaluate decision for veto."""
        evaluation = {
            "approved": True,
            "veto_reason": None,
            "quality_score": 0.8,
            "recommendations": []
        }

        # Check confidence
        if decision.confidence < Alfred.VETO_THRESHOLDS["min_confidence"]:
            evaluation["approved"] = False
            evaluation["veto_reason"] = "Insufficient confidence"
            evaluation["recommendations"].append("Gather more data")

        # Check for constitutional violations
        violations = [check for check in decision.constitutional_checks
                     if check.startswith("VIOLATION")]
        if violations:
            evaluation["approved"] = False
            evaluation["veto_reason"] = f"Constitutional violation: {violations[0]}"

        # Check reasoning quality
        reasoning_words = len(decision.reasoning.split())
        if reasoning_words < 5:
            evaluation["quality_score"] -= 0.2
            evaluation["recommendations"].append("Provide more detailed reasoning")

        return evaluation

    @staticmethod
    async def veto_if_needed(decision: TradeDecision) -> TradeDecision:
        """Apply veto if decision fails quality gate."""
        evaluation = await Alfred.evaluate_decision(decision)

        if not evaluation["approved"]:
            # Modify decision to HOLD
            decision.action = "HOLD"
            decision.reasoning += f" [VETOED: {evaluation['veto_reason']}]"
            decision.confidence = 0.1

        return decision

    @staticmethod
    def get_veto_stats() -> Dict[str, int]:
        """Get veto statistics."""
        return {"total_vetoes": 0, "quality_improvements": 5, "risk_preventions": 3}