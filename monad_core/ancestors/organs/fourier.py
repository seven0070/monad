"""
Fourier ancestral organ - Frequency domain analysis.
Decomposes market signals into frequency components.
"""

import numpy as np
from scipy import fft
from monad_core.ancestors.base import BaseOrgan
from monad_core.api.models import PerceptionInput, PerceptionOutput


class FourierOrgan(BaseOrgan):
    """Fourier analysis for market frequency decomposition."""

    def __init__(self):
        super().__init__("fourier")

    async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
        """Analyze market data in frequency domain."""
        market_data = input_data.market_data

        prices = market_data.get("prices", [])
        if len(prices) < 16:  # Need minimum samples for FFT
            return self._create_output({"error": "Insufficient data for frequency analysis"}, 0.0)

        # Perform FFT
        fft_result = fft.fft(prices)
        frequencies = fft.fftfreq(len(prices))

        # Get magnitude spectrum
        magnitude = np.abs(fft_result)

        # Identify dominant frequencies
        dominant_freqs = self._find_dominant_frequencies(frequencies, magnitude)

        # Analyze signal characteristics
        signal_purity = self._calculate_signal_purity(magnitude)
        noise_level = self._estimate_noise_level(magnitude)

        perception = {
            "dominant_frequencies": dominant_freqs,
            "signal_purity": signal_purity,
            "noise_level": noise_level,
            "trend_cycle_dominance": "trend" if dominant_freqs[0]["freq"] < 0.1 else "cycle"
        }

        confidence = min(0.85, len(prices) / 256)  # Higher confidence with more data

        return self._create_output(perception, confidence)

    def _find_dominant_frequencies(self, frequencies: np.ndarray, magnitude: np.ndarray) -> list:
        """Find the most significant frequency components."""
        # Focus on positive frequencies
        pos_mask = frequencies > 0
        pos_freqs = frequencies[pos_mask]
        pos_magnitude = magnitude[pos_mask]

        # Get top 3 frequencies
        top_indices = np.argsort(pos_magnitude)[-3:][::-1]

        dominant = []
        for idx in top_indices:
            dominant.append({
                "freq": pos_freqs[idx],
                "magnitude": pos_magnitude[idx],
                "period": 1 / pos_freqs[idx] if pos_freqs[idx] > 0 else float('inf')
            })

        return dominant

    def _calculate_signal_purity(self, magnitude: np.ndarray) -> float:
        """Calculate how pure/clean the signal is."""
        total_power = np.sum(magnitude**2)
        max_power = np.max(magnitude**2)
        return max_power / total_power if total_power > 0 else 0.0

    def _estimate_noise_level(self, magnitude: np.ndarray) -> float:
        """Estimate noise level from high-frequency components."""
        # High frequencies typically represent noise
        high_freq_threshold = len(magnitude) // 4
        noise_power = np.sum(magnitude[high_freq_threshold:]**2)
        total_power = np.sum(magnitude**2)
        return noise_power / total_power if total_power > 0 else 1.0


ORGAN_CLASS = FourierOrgan