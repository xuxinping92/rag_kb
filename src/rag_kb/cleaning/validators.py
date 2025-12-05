from __future__ import annotations

from typing import List

from ..types import Chunk


def filter_useless_chunks(
    chunks: List[Chunk],
    min_chars: int = 30,
) -> List[Chunk]:
    """Filter out very short or empty chunks."""
    return [c for c in chunks if len(c.text.strip()) >= min_chars]
