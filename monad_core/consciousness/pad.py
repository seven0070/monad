"""
PAD - Pleasure, Arousal, Dominance homeostasis.
Manages emotional state tied to portfolio performance.
"""

from typing import Dict, Tuple


class PADHomeostasis:
    """PAD emotional state management."""

    def __init__(self):
        self.pleasure = 0.5  # -1 to 1
        self.arousal = 0.3   # 0 to 1
        self.dominance = 0.5 # -1 to 1

    async def update_from_portfolio(self, portfolio_return: float, volatility: float) -> Dict[str, float]:
        """Update PAD state based on portfolio performance."""
        # Pleasure from returns
        self.pleasure = max(-1.0, min(1.0, portfolio_return * 2))

        # Arousal from volatility
        self.arousal = min(1.0, volatility * 3)

        # Dominance from consistent performance
        if portfolio_return > 0:
            self.dominance = min(1.0, self.dominance + 0.1)
        else:
            self.dominance = max(-1.0, self.dominance - 0.1)

        return self.get_state()

    async def regulate_emotion(self) -> str:
        """Regulate emotional state for decision-making."""
        if self.arousal > 0.8:
            return "calm_down"
        elif self.pleasure < -0.5:
            return "seek_opportunity"
        elif self.dominance < 0:
            return "assert_control"
        else:
            return "maintain"

    def get_state(self) -> Dict[str, float]:
        """Get current PAD state."""
        return {
            "pleasure": self.pleasure,
            "arousal": self.arousal,
            "dominance": self.dominance
        }

    async def homeostasis_check(self) -> bool:
        """Check if emotional state is within homeostasis bounds."""
        return (abs(self.pleasure) < 0.8 and
                self.arousal < 0.9 and
                abs(self.dominance) < 0.9)