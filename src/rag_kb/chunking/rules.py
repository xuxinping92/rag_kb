from __future__ import annotations

from typing import List

from ..types import Chunk, ChunkMetadata, StructuredDocument


def chunk_by_length(
    sdoc: StructuredDocument,
    max_tokens: int = 512,
    overlap: int = 64,
) -> List[Chunk]:
    """Simple length-based chunking (character-based, stub)."""
    text = "\n".join(block.text for block in sdoc.blocks)
    chunks: List[Chunk] = []

    step = max_tokens
    i = 0
    idx = 0
    while i < len(text):
        end = i + step
        chunk_text = text[i:end]
        meta = ChunkMetadata(
            document_id=sdoc.id,
            section_title=None,
            section_index=None,
            page_range=None,
            order_in_document=idx,
        )
        chunks.append(
            Chunk(id=f"{sdoc.id}::chunk-{idx}", text=chunk_text, metadata=meta)
        )
        idx += 1
        i += step - overlap if overlap < step else step
    return chunks


def chunk_by_section(
    sdoc: StructuredDocument,
    max_tokens: int = 512,
) -> List[Chunk]:
    """Section-aware chunking stub: currently just delegates to chunk_by_length."""
    return chunk_by_length(sdoc, max_tokens=max_tokens, overlap=0)
