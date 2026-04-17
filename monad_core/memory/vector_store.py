"""
Vector store - FAISS wrapper for embeddings.
Semantic memory for patterns and concepts.
"""

import numpy as np
import faiss
import json
from typing import List, Dict, Any, Tuple


class VectorStore:
    """FAISS-based vector storage for semantic memory."""

    def __init__(self, dimension: int = 384):  # BERT embedding dimension
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []  # Store associated data

    async def add_vectors(self, vectors: List[np.ndarray], metadata: List[Dict[str, Any]]):
        """Add vectors to the index."""
        vectors_array = np.array(vectors).astype('float32')

        if vectors_array.shape[1] != self.dimension:
            raise ValueError(f"Vector dimension {vectors_array.shape[1]} doesn't match index dimension {self.dimension}")

        self.index.add(vectors_array)
        self.metadata.extend(metadata)

    async def search_similar(self, query_vector: np.ndarray, k: int = 5) -> List[Tuple[Dict[str, Any], float]]:
        """Search for similar vectors."""
        query_array = np.array([query_vector]).astype('float32')

        if query_array.shape[1] != self.dimension:
            raise ValueError(f"Query dimension {query_array.shape[1]} doesn't match index dimension {self.dimension}")

        distances, indices = self.index.search(query_array, k)

        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata):
                results.append((self.metadata[idx], float(distances[0][i])))

        return results

    async def save_index(self, filepath: str):
        """Save FAISS index to disk."""
        faiss.write_index(self.index, filepath)

        # Save metadata
        with open(filepath + ".meta", 'w') as f:
            json.dump(self.metadata, f)

    async def load_index(self, filepath: str):
        """Load FAISS index from disk."""
        self.index = faiss.read_index(filepath)

        # Load metadata
        try:
            with open(filepath + ".meta", 'r') as f:
                self.metadata = json.load(f)
        except FileNotFoundError:
            self.metadata = []

    def get_stats(self) -> Dict[str, Any]:
        """Get index statistics."""
        return {
            "total_vectors": self.index.ntotal,
            "dimension": self.dimension,
            "metadata_count": len(self.metadata)
        }