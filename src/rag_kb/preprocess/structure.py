from __future__ import annotations

from ..types import Document, StructuredBlock, StructuredDocument


def detect_sections_from_text(document: Document) -> StructuredDocument:
    """Turn raw document text into a minimal StructuredDocument (stub)."""
    block = StructuredBlock(
        type="paragraph", text=document.raw_content, page_num=None, extra={}
    )
    return StructuredDocument(
        id=document.id,
        path=document.path,
        blocks=[block],
        metadata=document.metadata,
    )
