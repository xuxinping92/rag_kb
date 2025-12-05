from __future__ import annotations

from typing import Any, Dict, List

from ..types import Chunk
from .embeddings import EmbeddingBackend
from .stores import VectorStore


class BaseRetriever:
    """Simple retriever that wraps an embedding backend and a vector store."""

    def __init__(self, store: VectorStore, embedding_backend: EmbeddingBackend):
        self.store = store
        self.embedding_backend = embedding_backend

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        filters: Dict[str, Any] | None = None,
    ) -> List[Chunk]:
        """Retrieve top-k chunks for a given query (stub)."""
        query_embedding = self.embedding_backend.embed_query(query)
        raise NotImplementedError("Implement retrieve using VectorStore.search")
