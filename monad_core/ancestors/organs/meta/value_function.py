"""
Value Function ancestral organ - Gut Feeling / Somatic Valuation.
Based on pre-conscious value function encoded by evolution and modulated by emotions.
Provides instantaneous "gut value" for market situations, modulated by PAD state.
"""

import numpy as np
from typing import Dict, Any
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class ValueFunctionOrgan(BaseOrgan):
    """Evolutionary gut feeling modulated by emotional state."""

    def __init__(self):
        super().__init__("value_function")
        # Simulate pre-conscious value encoding (evolved heuristics)
        self.evolutionary_base = self._initialize_evolutionary_base()

    def _initialize_evolutionary_base(self) -> Dict[str, float]:
        """Initialize innate value preferences from "evolutionary" learning."""
        return {
            "trend_following": 0.7,    # Survival heuristic: follow the crowd
            "contrarian": 0.3,         # Counter-intuitive: diverge when risky
            "safety_seeking": 0.8,     # Risk aversion encoded
            "opportunity_grabbing": 0.6,  # Opportunity exploitation
            "loss_aversion": 0.9       # Losses hurt more than gains feel good
        }

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Generate gut value modulated by PAD emotional state."""
        market_data = input_data.market_data
        prices = market_data.get("prices", [])
        context = input_data.context or {}

        if not prices:
            return self._create_output({"error": "No price data for valuation"}, 0.0)

        # Get current emotional state (PAD)
        pad_state = context.get("pad_state", {"pleasure": 0.5, "arousal": 0.5, "dominance": 0.5})

        # Calculate base evolutionary value
        gut_value = self._calculate_evolutionary_value(prices)

        # Modulate by emotional state
        modulated_value = self._apply_pad_modulation(gut_value, pad_state)

        perception = {
            "gut_value": modulated_value,
            "evolutionary_base": gut_value,
            "pad_modulation": pad_state,
            "valuation_signal": self._interpret_valuation(modulated_value),
            "confidence_from_gut": self._calculate_gut_confidence(prices, pad_state)
        }

        confidence = 0.75  # Gut feelings are inherently uncertain

        return self._create_output(perception, confidence)

    def _calculate_evolutionary_value(self, prices: list) -> float:
        """Calculate pre-conscious value from market data using evolved heuristics."""
        if len(prices) < 2:
            return 0.5

        # Trend strength (evolutionary: follow winners)
        price_change = (prices[-1] - prices[0]) / prices[0]
        trend_value = 0.5 + np.tanh(price_change * 5) * 0.5  # 0-1 range

        # Volatility (evolutionary: avoid unstable situations)
        volatility = np.std(np.diff(prices)) / np.mean(prices)
        stability_value = 1.0 - min(1.0, volatility * 10)

        # Momentum (evolutionary: moving with momentum = efficient)
        if len(prices) >= 5:
            recent_momentum = np.mean(np.diff(prices[-5:]))
            momentum_value = 0.5 + np.tanh(recent_momentum / np.std(prices) * 2) * 0.5
        else:
            momentum_value = 0.5

        # Weight evolutionary heuristics
        gut_value = (
            self.evolutionary_base["trend_following"] * trend_value +
            self.evolutionary_base["safety_seeking"] * stability_value +
            self.evolutionary_base["opportunity_grabbing"] * momentum_value
        ) / 3

        return gut_value

    def _apply_pad_modulation(self, base_value: float, pad_state: Dict[str, float]) -> float:
        """Modulate gut value by current emotional state (PAD)."""
        pleasure = pad_state.get("pleasure", 0.5)
        arousal = pad_state.get("arousal", 0.5)
        dominance = pad_state.get("dominance", 0.5)

        # Pleasure increases optimism (pushes value up)
        pleasure_effect = pleasure * 0.2

        # Arousal decreases certainty (pulls value toward 0.5)
        arousal_effect = -abs(arousal - 0.5) * 0.1

        # Dominance increases conviction (amplifies value move from 0.5)
        dominance_effect = (dominance - 0.5) * 0.1

        # Apply modulation
        modulated = base_value + pleasure_effect + arousal_effect + dominance_effect

        return float(np.clip(modulated, 0.0, 1.0))

    def _interpret_valuation(self, gut_value: float) -> str:
        """Interpret numerical gut value as trading signal."""
        if gut_value > 0.7:
            return "strongly_attractive"
        elif gut_value > 0.6:
            return "attractive"
        elif gut_value > 0.4:
            return "neutral"
        elif gut_value > 0.3:
            return "unattractive"
        else:
            return "strongly_repellent"

    def _calculate_gut_confidence(self, prices: list, pad_state: Dict[str, float]) -> float:
        """Confidence in gut feeling based on data and emotional stability."""
        # More data points = higher confidence
        data_confidence = min(0.9, len(prices) / 100)

        # Emotional stability reduces gut confidence uncertainty
        arousal = pad_state.get("arousal", 0.5)
        emotional_stability = 1.0 - abs(arousal - 0.5) * 2

        combined_confidence = data_confidence * emotional_stability

        return float(np.clip(combined_confidence, 0.0, 1.0))


ORGAN_CLASS = ValueFunctionOrgan