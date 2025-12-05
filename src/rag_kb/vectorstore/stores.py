from __future__ import annotations

from typing import Any, Dict, List

from ..config import VectorStoreConfig
from ..types import Chunk


class VectorStore:
    """Abstract base class for a vector store backend (stub)."""

    def __init__(self, config: VectorStoreConfig):
        self.config = config

    def add_chunks(self, chunks: List[Chunk], embeddings: List[List[float]]) -> None:
        """Add embeddings and corresponding chunks to the store (stub)."""
        raise NotImplementedError("Implement add_chunks in VectorStore")

    def search(
        self,
        query_embedding: List[float],
        top_k: int = 5,
        filters: Dict[str, Any] | None = None,
    ):
        """Search for nearest neighbors (stub)."""
        raise NotImplementedError("Implement search in VectorStore")


class ChromaVectorStore(VectorStore):
    """Placeholder for a Chroma-based vector store implementation."""

    pass


class QdrantVectorStore(VectorStore):
    """Placeholder for a Qdrant-based vector store implementation."""

    pass
