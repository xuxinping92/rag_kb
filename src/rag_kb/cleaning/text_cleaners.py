from __future__ import annotations

from typing import List

from ..types import Chunk


def clean_chunk_text(chunk: Chunk) -> Chunk:
    """Apply fine-grained cleaning rules to a single chunk (stub)."""
    text = chunk.text
    chunk.text = text
    return chunk


def clean_chunks(chunks: List[Chunk]) -> List[Chunk]:
    """Clean a list of chunks."""
    return [clean_chunk_text(c) for c in chunks]
