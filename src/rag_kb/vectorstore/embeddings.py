from __future__ import annotations

from typing import List

from ..config import EmbeddingConfig


class EmbeddingBackend:
    """Abstraction over a text embedding backend (stub)."""

    def __init__(self, config: EmbeddingConfig):
        self.config = config

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Embed multiple texts into vectors (stub)."""
        raise NotImplementedError("Implement embed_texts in EmbeddingBackend")

    def embed_query(self, text: str) -> List[float]:
        """Convenience wrapper to embed a single query string."""
        return self.embed_texts([text])[0]
