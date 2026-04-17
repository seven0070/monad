"""
Pydantic models for Monad API requests and responses.
"""

from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field
from datetime import datetime


class PerceptionInput(BaseModel):
    """Input data for perception processing."""
    market_data: Dict[str, Any] = Field(..., description="Market data dictionary")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    context: Optional[Dict[str, Any]] = None


class PerceptionOutput(BaseModel):
    """Output from ancestral organ perception."""
    organ_name: str
    perception: Dict[str, Any]
    confidence: float = Field(ge=0.0, le=1.0)
    timestamp: datetime


class DecisionInput(BaseModel):
    """Input for decision making."""
    perceptions: List[PerceptionOutput]
    portfolio_state: Dict[str, Any]
    risk_parameters: Dict[str, float]


class TradeDecision(BaseModel):
    """Trading decision output."""
    action: str  # "BUY", "SELL", "HOLD"
    symbol: str
    quantity: float
    price: Optional[float]
    reasoning: str
    confidence: float
    constitutional_checks: List[str]


class LearningInput(BaseModel):
    """Input for learning and memory updates."""
    decision: TradeDecision
    outcome: Dict[str, Any]
    feedback: Optional[str]


class IntrospectResponse(BaseModel):
    """Response for introspection endpoint."""
    system_state: Dict[str, Any]
    active_organs: List[str]
    recent_decisions: List[TradeDecision]
    consciousness_metrics: Dict[str, float]


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    uptime: float
    version: str
    active_connections: int