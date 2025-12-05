from __future__ import annotations

from typing import List

from ..types import Chunk
from ..vectorstore.embeddings import EmbeddingBackend


def semantic_merge_small_chunks(
    chunks: List[Chunk],
    embedding_backend: EmbeddingBackend,
) -> List[Chunk]:
    """Semantic post-processing of chunks (stub)."""
    return chunks
