"""
Guidance - HMAC proof chain stub.
Provides decision auditability and integrity.
"""

import hmac
import hashlib
from typing import List, Dict, Any
from datetime import datetime


class Guidance:
    """Proof chain system for decision integrity."""

    def __init__(self, secret_key: str = "monad_secret"):
        self.secret_key = secret_key.encode()
        self.chain = []

    async def create_proof(self, decision_data: Dict[str, Any]) -> str:
        """Create HMAC proof for decision."""
        # Create message from decision data
        message = str(sorted(decision_data.items())).encode()

        # Generate HMAC
        proof = hmac.new(self.secret_key, message, hashlib.sha256).hexdigest()

        # Add to chain
        self.chain.append({
            "timestamp": datetime.utcnow().isoformat(),
            "decision": decision_data,
            "proof": proof
        })

        return proof

    async def verify_proof(self, decision_data: Dict[str, Any], proof: str) -> bool:
        """Verify HMAC proof integrity."""
        message = str(sorted(decision_data.items())).encode()
        expected_proof = hmac.new(self.secret_key, message, hashlib.sha256).hexdigest()

        return hmac.compare_digest(proof, expected_proof)

    async def get_chain_length(self) -> int:
        """Get length of proof chain."""
        return len(self.chain)

    def get_recent_proofs(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent proof entries."""
        return self.chain[-limit:] if self.chain else []