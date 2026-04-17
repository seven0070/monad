"""
API endpoints for Monad system.
"""

from typing import List
from fastapi import APIRouter, HTTPException
from monad_core.api.models import (
    PerceptionInput, PerceptionOutput, DecisionInput, TradeDecision,
    LearningInput, IntrospectResponse, HealthResponse
)
from monad_core.ancestors.registry import AncestorRegistry
from monad_core.consciousness.gnw import GlobalWorkspace
from monad_core.governance.constitution import Constitution
from monad_core.memory.episodic import EpisodicMemory
import time
import psutil

router = APIRouter()


@router.post("/perceive", response_model=List[PerceptionOutput])
async def perceive(input_data: PerceptionInput) -> List[PerceptionOutput]:
    """Process input through all active ancestral organs."""
    try:
        perceptions = await AncestorRegistry.perceive_all(input_data)
        return perceptions
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Perception failed: {str(e)}")


@router.post("/decide", response_model=TradeDecision)
async def decide(input_data: DecisionInput) -> TradeDecision:
    """Make a trading decision based on perceptions."""
    try:
        # Integrate perceptions through consciousness
        integrated = await GlobalWorkspace.integrate_perceptions(input_data.perceptions)

        # Generate decision
        decision = await GlobalWorkspace.make_decision(integrated, input_data.portfolio_state)

        # Apply constitutional checks
        validated_decision = await Constitution.validate_decision(decision, input_data.risk_parameters)

        return validated_decision
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Decision failed: {str(e)}")


@router.post("/learn")
async def learn(input_data: LearningInput):
    """Update memory and evolve based on decision outcomes."""
    try:
        await EpisodicMemory.store_experience(input_data.decision, input_data.outcome)
        # Trigger evolution if needed
        return {"status": "learned"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Learning failed: {str(e)}")


@router.get("/introspect/{decision_id}", response_model=IntrospectResponse)
async def introspect(decision_id: str) -> IntrospectResponse:
    """Inspect system state and decision history."""
    try:
        system_state = {
            "active_organs": AncestorRegistry.get_active_organs(),
            "consciousness_level": await GlobalWorkspace.get_consciousness_level(),
            "portfolio_health": await Constitution.get_portfolio_health()
        }

        recent_decisions = await EpisodicMemory.get_recent_decisions(limit=10)
        consciousness_metrics = await GlobalWorkspace.get_metrics()

        return IntrospectResponse(
            system_state=system_state,
            active_organs=system_state["active_organs"],
            recent_decisions=recent_decisions,
            consciousness_metrics=consciousness_metrics
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Introspection failed: {str(e)}")


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """System health check."""
    return HealthResponse(
        status="healthy",
        uptime=time.time(),  # Simplified
        version="1.0.0",
        active_connections=len(psutil.net_connections())
    )