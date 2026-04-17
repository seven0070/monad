"""
SONA - Self-optimizing neural adaptation.
Adapts system parameters based on performance.
"""

import numpy as np
from typing import Dict, Any, List


class SONA:
    """Self-optimizing neural adaptation."""

    def __init__(self):
        self.parameters = {
            "learning_rate": 0.01,
            "attention_threshold": 0.5,
            "risk_tolerance": 0.7,
            "confidence_minimum": 0.4
        }
        self.performance_history = []

    async def adapt(self, performance_metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Adapt parameters based on performance."""
        self.performance_history.append(performance_metrics)

        if len(self.performance_history) < 10:
            return {"status": "insufficient_data"}

        # Analyze performance trends
        recent_performance = self.performance_history[-10:]
        adaptation_needed = self._analyze_performance_trends(recent_performance)

        if adaptation_needed:
            changes = await self._optimize_parameters(recent_performance)
            return {"status": "adapted", "changes": changes}
        else:
            return {"status": "no_adaptation_needed"}

    async def _optimize_parameters(self, performance_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Optimize system parameters."""
        changes = {}

        # Adjust learning rate based on convergence
        convergence_rate = np.mean([p.get("convergence_speed", 0.5) for p in performance_data])
        if convergence_rate < 0.3:
            self.parameters["learning_rate"] *= 0.9
            changes["learning_rate"] = "decreased"
        elif convergence_rate > 0.7:
            self.parameters["learning_rate"] *= 1.1
            changes["learning_rate"] = "increased"

        # Adjust risk tolerance based on drawdown
        avg_drawdown = np.mean([p.get("max_drawdown", 0.05) for p in performance_data])
        if avg_drawdown > 0.1:
            self.parameters["risk_tolerance"] *= 0.95
            changes["risk_tolerance"] = "decreased"

        # Adjust attention threshold based on signal quality
        signal_quality = np.mean([p.get("signal_quality", 0.6) for p in performance_data])
        if signal_quality > 0.8:
            self.parameters["attention_threshold"] *= 0.95
            changes["attention_threshold"] = "decreased"

        return changes

    def _analyze_performance_trends(self, performance_data: List[Dict[str, Any]]) -> bool:
        """Analyze if adaptation is needed."""
        if len(performance_data) < 5:
            return False

        # Check for declining performance
        returns = [p.get("total_return", 0) for p in performance_data]
        if len(returns) >= 3:
            trend = np.polyfit(range(len(returns)), returns, 1)[0]
            if trend < -0.01:  # Declining trend
                return True

        # Check for increasing volatility
        volatilities = [p.get("volatility", 0.1) for p in performance_data]
        if volatilities[-1] > np.mean(volatilities) * 1.5:
            return True

        return False

    def get_current_parameters(self) -> Dict[str, Any]:
        """Get current optimized parameters."""
        return self.parameters.copy()