"""
Ancestral organs tests.
"""

import pytest
from monad_core.ancestors.organs.newton import NewtonOrgan
from monad_core.ancestors.organs.fourier import FourierOrgan
from monad_core.api.models import PerceptionInput


@pytest.mark.asyncio
async def test_newton_organ():
    """Test Newton organ perception."""
    organ = NewtonOrgan()
    input_data = PerceptionInput(
        market_data={"prices": [100, 101, 102, 103, 102]},
        timestamp="2024-01-01T00:00:00Z"
    )

    result = await organ.perceive(input_data)

    assert result.organ_name == "newton"
    assert "momentum" in result.perception
    assert "acceleration" in result.perception
    assert 0 <= result.confidence <= 1


@pytest.mark.asyncio
async def test_fourier_organ():
    """Test Fourier organ perception."""
    organ = FourierOrgan()
    prices = [100 + 10 * (i % 10) / 10 for i in range(50)]  # Some pattern
    input_data = PerceptionInput(
        market_data={"prices": prices},
        timestamp="2024-01-01T00:00:00Z"
    )

    result = await organ.perceive(input_data)

    assert result.organ_name == "fourier"
    assert "dominant_frequencies" in result.perception
    assert "signal_purity" in result.perception
    assert 0 <= result.confidence <= 1


@pytest.mark.asyncio
async def test_insufficient_data():
    """Test organs with insufficient data."""
    organ = FourierOrgan()
    input_data = PerceptionInput(
        market_data={"prices": [100, 101]},  # Too few data points
        timestamp="2024-01-01T00:00:00Z"
    )

    result = await organ.perceive(input_data)

    assert result.organ_name == "fourier"
    assert "error" in result.perception
    assert result.confidence == 0.0