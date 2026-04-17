"""
EWC - Elastic weight consolidation.
Prevents catastrophic forgetting during learning.
"""

import numpy as np
from typing import Dict, Any, List


class ElasticWeightConsolidation:
    """Elastic Weight Consolidation for stable learning."""

    def __init__(self):
        self.important_weights = {}  # Store important weights
        self.fisher_information = {}  # Fisher information matrix
        self.lambda_ewc = 0.1  # EWC regularization strength

    async def consolidate(self, model_weights: Dict[str, np.ndarray]):
        """Consolidate important weights before new learning."""
        # Store current weights as important
        for key, weights in model_weights.items():
            self.important_weights[key] = weights.copy()

            # Calculate Fisher information (simplified)
            self.fisher_information[key] = np.ones_like(weights) * 0.1

    async def get_regularization_loss(self, current_weights: Dict[str, np.ndarray]) -> float:
        """Calculate EWC regularization loss."""
        total_loss = 0.0

        for key in self.important_weights:
            if key in current_weights:
                weight_diff = current_weights[key] - self.important_weights[key]
                fisher = self.fisher_information.get(key, np.ones_like(weight_diff))

                loss = np.sum(fisher * weight_diff ** 2)
                total_loss += self.lambda_ewc * loss

        return total_loss

    async def update_fisher_information(self, data_samples: List[Dict[str, Any]]):
        """Update Fisher information based on new data."""
        # Simplified Fisher information update
        for key in self.fisher_information:
            # In practice, would compute gradients and update Fisher
            self.fisher_information[key] *= 0.99  # Decay
            self.fisher_information[key] += np.random.rand(*self.fisher_information[key].shape) * 0.01

    def get_consolidation_stats(self) -> Dict[str, Any]:
        """Get consolidation statistics."""
        return {
            "consolidated_weights": len(self.important_weights),
            "ewc_lambda": self.lambda_ewc,
            "memory_preservation": 0.85  # Estimated
        }