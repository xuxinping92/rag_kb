from __future__ import annotations

from typing import List

from ..config import RAGConfig
from ..types import Chunk, StructuredDocument
from ..vectorstore.embeddings import EmbeddingBackend
from .rules import chunk_by_length, chunk_by_section
from .semantic import semantic_merge_small_chunks


def chunk_document(
    sdoc: StructuredDocument,
    config: RAGConfig,
    embedding_backend: EmbeddingBackend | None = None,
) -> List[Chunk]:
    """Chunk a structured document according to configuration."""
    strategy = config.chunking.strategy

    if strategy == "section_then_length":
        chunks = chunk_by_section(sdoc, max_tokens=config.chunking.max_tokens)
    elif strategy == "length":
        chunks = chunk_by_length(
            sdoc,
            max_tokens=config.chunking.max_tokens,
            overlap=config.chunking.overlap_tokens,
        )
    else:
        chunks = chunk_by_length(
            sdoc,
            max_tokens=config.chunking.max_tokens,
            overlap=config.chunking.overlap_tokens,
        )

    if config.chunking.use_semantic_merge and embedding_backend is not None:
        chunks = semantic_merge_small_chunks(chunks, embedding_backend)

    return chunks
