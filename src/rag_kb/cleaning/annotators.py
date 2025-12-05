from __future__ import annotations

from typing import List

from ..types import Chunk


def annotate_chunk_positions(chunks: List[Chunk]) -> List[Chunk]:
    """Annotate chunks with order information inside a document."""
    for i, c in enumerate(chunks):
        c.metadata.order_in_document = i
    return chunks
