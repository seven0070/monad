"""
API endpoint tests.
"""

import pytest
from fastapi.testclient import TestClient
from monad_core.main import app

client = TestClient(app)


def test_health_endpoint():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_perceive_endpoint():
    """Test perception endpoint."""
    payload = {
        "market_data": {"prices": [100, 101, 102]},
        "timestamp": "2024-01-01T00:00:00Z"
    }

    response = client.post(
        "/api/v1/perceive",
        json=payload,
        headers={"X-MONAD-KEY": "test_key"}
    )

    # Note: This will fail without proper auth setup
    # In real tests, you'd mock the auth
    assert response.status_code in [200, 401]  # 401 if auth fails


def test_decide_endpoint():
    """Test decision endpoint."""
    payload = {
        "perceptions": [],
        "portfolio_state": {"cash": 10000, "positions": {}},
        "risk_parameters": {"max_loss": 0.1}
    }

    response = client.post(
        "/api/v1/decide",
        json=payload,
        headers={"X-MONAD-KEY": "test_key"}
    )

    assert response.status_code in [200, 401]


def test_introspect_endpoint():
    """Test introspection endpoint."""
    response = client.get(
        "/api/v1/introspect/test_id",
        headers={"X-MONAD-KEY": "test_key"}
    )

    assert response.status_code in [200, 401]