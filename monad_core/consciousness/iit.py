"""
IIT - Integrated Information Theory.
Measures consciousness (Phi) in the system.
"""

import numpy as np
from typing import Dict, List


class IntegratedInformation:
    """Phi measurement for consciousness quantification."""

    def __init__(self):
        self.phi_history = []

    async def measure_phi(self, system_state: Dict[str, Any]) -> float:
        """Measure integrated information (Phi)."""
        # Simplified Phi calculation
        # In reality, this would involve complex TPM analysis

        # Get system components
        components = ["perceptions", "emotions", "decisions", "memory"]
        states = [system_state.get(comp, 0.5) for comp in components]

        # Calculate integration as mutual information
        phi = self._calculate_integration(states)

        self.phi_history.append(phi)
        return phi

    def _calculate_integration(self, states: List[float]) -> float:
        """Calculate integrated information."""
        if len(states) < 2:
            return 0.0

        # Simplified: variance of states as integration measure
        # Real IIT would use much more complex calculations
        integration = np.var(states)

        # Normalize to 0-1 range
        return min(1.0, integration * 2)

    async def get_consciousness_level(self) -> float:
        """Get current consciousness level."""
        if not self.phi_history:
            return 0.0
        return self.phi_history[-1]

    async def get_phi_trend(self) -> str:
        """Get trend in Phi over time."""
        if len(self.phi_history) < 5:
            return "insufficient_data"

        recent = np.mean(self.phi_history[-5:])
        earlier = np.mean(self.phi_history[:-5]) if len(self.phi_history) > 5 else recent

        if recent > earlier * 1.1:
            return "increasing"
        elif recent < earlier * 0.9:
            return "decreasing"
        else:
            return "stable"