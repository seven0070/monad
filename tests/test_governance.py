"""
Governance layer tests.
"""

import pytest
from monad_core.governance.constitution import Constitution
from monad_core.governance.alfred import Alfred
from monad_core.api.models import TradeDecision


@pytest.mark.asyncio
async def test_constitution_validation():
    """Test constitutional decision validation."""
    decision = TradeDecision(
        action="BUY",
        symbol="TEST",
        quantity=100,
        price=50.0,
        reasoning="Test trade",
        confidence=0.8,
        constitutional_checks=[]
    )

    risk_params = {"max_position": 10000}
    validated = await Constitution.validate_decision(decision, risk_params)

    assert isinstance(validated, TradeDecision)
    assert len(validated.constitutional_checks) > 0


@pytest.mark.asyncio
async def test_alfred_veto():
    """Test Alfred veto system."""
    decision = TradeDecision(
        action="BUY",
        symbol="TEST",
        quantity=100,
        price=50.0,
        reasoning="Low confidence trade",
        confidence=0.2,  # Below threshold
        constitutional_checks=[]
    )

    evaluation = await Alfred.evaluate_decision(decision)

    assert not evaluation["approved"]
    assert "confidence" in evaluation["veto_reason"].lower()


@pytest.mark.asyncio
async def test_alfred_approval():
    """Test Alfred approval for good decisions."""
    decision = TradeDecision(
        action="HOLD",
        symbol="TEST",
        quantity=0,
        reasoning="Detailed market analysis shows equilibrium",
        confidence=0.9,
        constitutional_checks=[]
    )

    evaluation = await Alfred.evaluate_decision(decision)

    assert evaluation["approved"]
    assert evaluation["quality_score"] > 0.5


def test_constitution_articles():
    """Test constitution article access."""
    articles = Constitution.get_articles()
    assert len(articles) == 8
    assert 1 in articles
    assert "Capital" in articles[1]